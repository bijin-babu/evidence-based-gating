"""Deployment check (Giovani's request): do repaired YAMLs still run on a real cluster?

    python deploy_check.py [--n 10] [--seed 7] [--wait 240]

Picks N random resources that the gate ACCEPTED in the 150-resource run (half from
'together', half from 'chain'), deploys the ORIGINAL and the REPAIRED YAML side by side
in separate namespaces of a local kind cluster, waits, and compares the outcome.
Missing chart dependencies (ServiceAccount, ConfigMaps, Secrets, PVCs) are created as
placeholders in BOTH namespaces, so the only difference between the two sides is the repair.

    repaired_worse  : the repaired version does worse than the original (rejected by the API
                      server, or original runs but repaired does not) -> the repair broke it
    same            : both behave the same (both run, or both fail for reasons outside the repair,
                      e.g. a missing ConfigMap/Secret from the Helm chart)
    repaired_better : repaired runs but the original does not

Writes runs/deploy_check.csv and prints a summary.
"""
import argparse, csv, glob, json, os, random, subprocess, tempfile, time
import yaml

WORKLOADS = {"Deployment", "StatefulSet", "DaemonSet", "Pod", "Job", "CronJob", "ReplicaSet"}


def sh(*args, timeout=120):
    r = subprocess.run(args, capture_output=True, text=True, timeout=timeout)
    return r.returncode, (r.stdout + r.stderr).strip()


def apply(doc, ns):
    doc = json.loads(json.dumps(doc))                    # copy
    (doc.get("metadata") or {}).pop("namespace", None)   # force our test namespace
    with tempfile.NamedTemporaryFile("w", suffix=".yaml", delete=False) as f:
        yaml.safe_dump(doc, f); p = f.name
    rc, out = sh("kubectl", "apply", "-n", ns, "-f", p)
    os.unlink(p)
    return rc == 0, out.splitlines()[-1][:200] if out else ""


def pod_state(ns):
    rc, out = sh("kubectl", "get", "pods", "-n", ns, "-o", "json")
    if rc != 0:
        return "error", out[:120]
    pods = json.loads(out)["items"]
    if not pods:
        return "no_pods", ""
    reasons = []
    ok = True
    for p in pods:
        st = p.get("status", {})
        phase = st.get("phase")
        if phase == "Succeeded":
            continue
        cs = st.get("containerStatuses") or []
        if phase == "Running" and cs and all(c.get("ready") for c in cs):
            continue
        ok = False
        for c in cs + (st.get("initContainerStatuses") or []):
            w = (c.get("state") or {}).get("waiting") or (c.get("state") or {}).get("terminated") or {}
            if w.get("reason"):
                reasons.append(w["reason"])
        for cond in st.get("conditions") or []:
            if cond.get("status") == "False" and cond.get("reason"):
                reasons.append(cond["reason"])
        if not reasons:
            reasons.append(phase or "Unknown")
    return ("running" if ok else "not_running"), ",".join(sorted(set(reasons)))[:150]


def pod_spec(doc):
    k, sp = doc.get("kind"), doc.get("spec") or {}
    if k == "Pod":
        return sp
    if k == "CronJob":
        return (((sp.get("jobTemplate") or {}).get("spec") or {}).get("template") or {}).get("spec") or {}
    return (sp.get("template") or {}).get("spec") or {}


def stub_dependencies(docs, ns):
    """Create placeholder ServiceAccounts, ConfigMaps, Secrets and PVCs that the chart would
    normally provide, so original and repaired YAML get the same environment and only the
    repair differs. Both versions' references are collected, so neither side is favoured."""
    sas, cms, secs, pvcs = set(), {}, {}, set()
    for doc in docs:
        ps = pod_spec(doc)
        if not ps:
            continue
        for key in ("serviceAccountName", "serviceAccount"):
            if ps.get(key):
                sas.add(ps[key])
        for v in ps.get("volumes") or []:
            if (v.get("configMap") or {}).get("name"):
                cms.setdefault(v["configMap"]["name"], set()).update(i.get("key") for i in v["configMap"].get("items") or [])
            if (v.get("secret") or {}).get("secretName"):
                secs.setdefault(v["secret"]["secretName"], set()).update(i.get("key") for i in v["secret"].get("items") or [])
            if (v.get("persistentVolumeClaim") or {}).get("claimName"):
                pvcs.add(v["persistentVolumeClaim"]["claimName"])
            for src in (v.get("projected") or {}).get("sources") or []:
                if (src.get("configMap") or {}).get("name"):
                    cms.setdefault(src["configMap"]["name"], set())
                if (src.get("secret") or {}).get("name"):
                    secs.setdefault(src["secret"]["name"], set())
        for c in (ps.get("containers") or []) + (ps.get("initContainers") or []):
            for ef in c.get("envFrom") or []:
                if (ef.get("configMapRef") or {}).get("name"):
                    cms.setdefault(ef["configMapRef"]["name"], set())
                if (ef.get("secretRef") or {}).get("name"):
                    secs.setdefault(ef["secretRef"]["name"], set())
            for e in c.get("env") or []:
                vf = e.get("valueFrom") or {} if isinstance(e, dict) else {}
                if (vf.get("configMapKeyRef") or {}).get("name"):
                    cms.setdefault(vf["configMapKeyRef"]["name"], set()).add(vf["configMapKeyRef"].get("key"))
                if (vf.get("secretKeyRef") or {}).get("name"):
                    secs.setdefault(vf["secretKeyRef"]["name"], set()).add(vf["secretKeyRef"].get("key"))
    for n in sas:
        sh("kubectl", "create", "serviceaccount", n, "-n", ns)
    for n, keys in cms.items():
        keys = [k for k in keys if k] or ["placeholder"]
        sh("kubectl", "create", "configmap", n, "-n", ns, *[f"--from-literal={k}=x" for k in keys])
    for n, keys in secs.items():
        keys = [k for k in keys if k] or ["placeholder"]
        sh("kubectl", "create", "secret", "generic", n, "-n", ns, *[f"--from-literal={k}=x" for k in keys])
    for n in pvcs:
        pvc = dict(apiVersion="v1", kind="PersistentVolumeClaim", metadata=dict(name=n),
                   spec=dict(accessModes=["ReadWriteOnce"], resources=dict(requests=dict(storage="1Gi"))))
        apply(pvc, ns)
    return len(sas) + len(cms) + len(secs) + len(pvcs)


def last_warning(ns):
    rc, out = sh("kubectl", "get", "events", "-n", ns, "--field-selector", "type=Warning",
                 "-o", "jsonpath={range .items[*]}{.reason}: {.message}{\"\\n\"}{end}")
    lines = [l for l in out.splitlines() if l.strip()] if rc == 0 else []
    return lines[-1][:150] if lines else ""


def outcome(doc, ns, wait):
    ok, msg = apply(doc, ns)
    if not ok:
        return "apply_failed", msg
    if doc.get("kind") not in WORKLOADS:
        return "applied", ""                              # Service, Ingress, ServiceAccount, ...
    if doc.get("kind") == "CronJob":
        return "applied", "CronJob (not triggered)"
    t0 = time.time(); state = ("not_running", "")
    while time.time() - t0 < wait:
        state = pod_state(ns)
        if state[0] == "running":
            break
        time.sleep(10)
    if state[0] == "no_pods":
        state = ("no_pods", last_warning(ns))
    return state


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=10)
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--wait", type=int, default=180, help="seconds to wait for pods")
    ap.add_argument("--gate", choices=["v1", "v2", "secpatch"], default="v1",
                    help="v2: only repairs gate v2 accepts; secpatch: the security-only patches "
                         "(runs/px_large_<cond>_secpatch, made by secpatch.py)")
    a = ap.parse_args()

    pool = []
    for cond in ("together", "chain"):
        pattern = (f"runs/px_large_{cond}_secpatch/case_*/case_result.json" if a.gate == "secpatch"
                   else f"runs/px_large_{cond}/gated/case_*/case_result.json")
        for cr_path in sorted(glob.glob(pattern)):
            cr = json.load(open(cr_path))
            if cr.get("decision") == "ACCEPT" and not cr.get("output_unchanged"):
                pool.append((cond, os.path.dirname(cr_path)))
    if a.gate == "v2":
        v2ok = set()
        for cond in ("together", "chain"):
            for r in csv.DictReader(open(f"runs/gatev2_px_large_{cond}_cases.csv")):
                if r["v2_decision"] == "ACCEPT":
                    v2ok.add((cond, r["case"]))
        pool = [p for p in pool if (p[0], os.path.basename(p[1])) in v2ok]
    rnd = random.Random(a.seed)
    pick = [x for c in ("together", "chain") for x in rnd.sample([p for p in pool if p[0] == c], a.n // 2)]
    print(f"gate {a.gate} accepted & changed: {len(pool)} resources; testing {len(pick)} (seed {a.seed})\n")

    rows = []
    for i, (cond, d) in enumerate(pick, 1):
        orig = yaml.safe_load(open(os.path.join(d, "original.yaml")))
        gen = yaml.safe_load(open(os.path.join(d, "generated.yaml")))
        case = os.path.basename(d)
        res = {}
        for side, doc in (("original", orig), ("repaired", gen)):
            ns = f"dc-{i:02d}-{side[0]}"
            sh("kubectl", "create", "namespace", ns)
            stub_dependencies([orig, gen], ns)
            res[side] = outcome(doc, ns, a.wait)
        # apply_failed (rejected by the API server) < not running < running/applied
        level = lambda s: 0 if s[0] in ("apply_failed", "error") else 2 if s[0] in ("running", "applied") else 1
        lo, lr = level(res["original"]), level(res["repaired"])
        verdict = "same" if lo == lr else "repaired_worse" if lr < lo else "repaired_better"
        row = dict(condition=cond, case=case, kind=orig.get("kind"), name=(orig.get("metadata") or {}).get("name"),
                   original=res["original"][0], original_detail=res["original"][1],
                   repaired=res["repaired"][0], repaired_detail=res["repaired"][1], verdict=verdict)
        rows.append(row)
        print(f"{i:2d} {cond:8} {case} {row['kind']:<12} original={row['original']:<12} repaired={row['repaired']:<12} {verdict}")
        for side in ("original", "repaired"):
            if row[side + "_detail"]:
                print(f"      {side}: {row[side + '_detail']}")
        for side in ("o", "r"):
            subprocess.Popen(["kubectl", "delete", "namespace", f"dc-{i:02d}-{side}", "--wait=false"],
                             stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    os.makedirs("runs", exist_ok=True)
    out_csv = {"v1": "runs/deploy_check.csv", "v2": "runs/deploy_check_gatev2.csv",
               "secpatch": "runs/deploy_check_secpatch.csv"}[a.gate]
    with open(out_csv, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    from collections import Counter
    print("\nSUMMARY", dict(Counter(r["verdict"] for r in rows)))
    print("repaired runs or applies:", sum(r["repaired"] in ("running", "applied") for r in rows), "/", len(rows))
    print("original runs or applies:", sum(r["original"] in ("running", "applied") for r in rows), "/", len(rows))
    print("saved", out_csv)


if __name__ == "__main__":
    main()

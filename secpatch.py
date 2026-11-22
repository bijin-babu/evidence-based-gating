"""Security-only patch: keep ONLY the security-setting changes of an LLM repair.

Gate v2 showed that almost every LLM repair also changes things that are not security
settings (namespace, image, template metadata, imagePullSecrets, affinity, env ...), so
accepting or rejecting whole repairs gives either harm or zero automation. This script
instead builds, for every resource, a SECURITY-ONLY PATCH:

    start from the ORIGINAL YAML and copy across only these changes from the LLM's proposal
      pod level      : securityContext, automountServiceAccountToken (unless the chart gives
                       that ServiceAccount RBAC permissions), hostNetwork/hostPID/hostIPC (only
                       to turn them off), seccomp/AppArmor annotations
      each container : securityContext, resources, livenessProbe, readinessProbe,
                       startupProbe, imagePullPolicy   (containers matched by NAME)
      ServiceAccount : automountServiceAccountToken: false (unless bound to a Role)
    everything else in the proposal is ignored (and listed as "skipped" for the developer)

No LLM calls. The result is written as a normal results folder, so evaluate.py, compare.py
and deploy_check.py score it exactly like the other conditions:

    python secpatch.py runs/px_large_together --chart-root $P      -> runs/px_large_together_secpatch/
    python secpatch.py runs/px_large_baseline --chart-root $P      -> runs/px_large_baseline_secpatch/

Decision: ACCEPT if the patch changes anything, otherwise DEFER (original kept).
"""
import argparse
import copy
import glob
import json
import os

import yaml

from preserve import WORKLOAD_KINDS, diff_paths, pod_spec, sa_has_rbac

C_KEYS = ("securityContext", "resources", "livenessProbe", "readinessProbe", "startupProbe", "imagePullPolicy")
HOST_KEYS = ("hostNetwork", "hostPID", "hostIPC")
ANNOT_HINTS = ("seccomp", "apparmor")


def sa_bound(name, chart_docs):
    for d in chart_docs or []:
        if (d or {}).get("kind") in ("RoleBinding", "ClusterRoleBinding"):
            for s in d.get("subjects") or []:
                if (s or {}).get("kind") == "ServiceAccount" and s.get("name") == name:
                    return True
    return False


def template_meta(doc):
    """The pod template's metadata dict (created if missing or null), or {} if there is no template."""
    if doc.get("kind") == "Pod":
        holder, key = doc, "metadata"
    else:
        spec = doc.get("spec") or {}
        if doc.get("kind") == "CronJob":
            spec = (spec.get("jobTemplate") or {}).get("spec") or {}
        holder, key = spec.get("template"), "metadata"
    if not isinstance(holder, dict):
        return {}
    if not isinstance(holder.get(key), dict):
        holder[key] = {}
    return holder[key]


def build_patch(orig, gen, chart_docs):
    """Return (patched_doc, applied[list], skipped[list])."""
    out = copy.deepcopy(orig)
    applied = []
    if not isinstance(gen, dict) or gen.get("kind") != orig.get("kind"):
        return out, applied, ["proposal has a different kind or is not valid YAML"]
    kind = orig.get("kind")
    if kind == "ServiceAccount":
        if gen.get("automountServiceAccountToken") is False and orig.get("automountServiceAccountToken") is not False:
            if sa_bound((orig.get("metadata") or {}).get("name"), chart_docs):
                pass
            else:
                out["automountServiceAccountToken"] = False
                applied.append("$.automountServiceAccountToken = false")
    elif kind in WORKLOAD_KINDS:
        po, pg, pout = pod_spec(orig), pod_spec(gen), pod_spec(out)
        if pg.get("securityContext") and pg.get("securityContext") != po.get("securityContext"):
            pout["securityContext"] = copy.deepcopy(pg["securityContext"]); applied.append("pod securityContext")
        if pg.get("automountServiceAccountToken") is False and po.get("automountServiceAccountToken") is not False:
            if not sa_has_rbac(orig, chart_docs):
                pout["automountServiceAccountToken"] = False; applied.append("pod automountServiceAccountToken = false")
        for k in HOST_KEYS:
            if po.get(k) is True and pg.get(k) in (False, None):
                pout[k] = False; applied.append(f"pod {k} = false")
        go = {c.get("name"): c for c in (pg.get("containers") or []) + (pg.get("initContainers") or [])}
        for c in (pout.get("containers") or []) + (pout.get("initContainers") or []):
            g = go.get(c.get("name"))
            if not g:
                continue
            for k in C_KEYS:
                if k in g and g[k] != c.get(k):
                    c[k] = copy.deepcopy(g[k]); applied.append(f"container {c.get('name')}: {k}")
        ga = (template_meta(copy.deepcopy(gen)).get("annotations") or {})
        tm = None                                   # only touch template metadata when an annotation is added
        for k, v in (ga.items() if isinstance(ga, dict) else []):
            cur = (template_meta(copy.deepcopy(out)).get("annotations") or {})
            if any(h in str(k).lower() for h in ANNOT_HINTS) and (cur if isinstance(cur, dict) else {}).get(k) != v:
                tm = tm if tm is not None else template_meta(out)
                if not isinstance(tm.get("annotations"), dict):
                    tm["annotations"] = {}          # also covers "annotations: null"
                tm["annotations"][k] = v; applied.append(f"annotation {k}")
    # what the proposal changed that we did NOT take
    taken = set(diff_paths(orig, out))
    skipped = [p for p in diff_paths(orig, gen) if p not in taken
               and not any(p.startswith(t) or t.startswith(p) for t in taken)]
    return out, applied, skipped


def checkov_ids(path):
    if not os.path.exists(path):
        return []
    d = json.load(open(path))
    if isinstance(d, list):
        d = next((x for x in d if x.get("check_type") == "kubernetes"), {})
    return [f["check_id"] for f in (d.get("results") or {}).get("failed_checks", [])]


def chart_docs_for(cr, chart_root, orig):
    f = os.path.join(chart_root, cr.get("dataset_file", "")) if chart_root else None
    if f and os.path.exists(f):
        try:
            return [d for d in yaml.safe_load_all(open(f)) if d]
        except yaml.YAMLError:
            pass
    return [orig]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("run_dir", help="e.g. runs/px_large_together or runs/px_large_baseline")
    ap.add_argument("--chart-root", default=os.environ.get("P"))
    a = ap.parse_args()
    run = a.run_dir.rstrip("/")
    src = os.path.join(run, "loop") if os.path.isdir(os.path.join(run, "loop")) else run
    dst = run + "_secpatch"
    n_acc = 0
    for cdir in sorted(glob.glob(os.path.join(src, "case_*"))):
        case = os.path.basename(cdir)
        cr = json.load(open(os.path.join(cdir, "case_result.json")))
        orig = yaml.safe_load(open(os.path.join(cdir, "original.yaml")))
        try:
            gen = yaml.safe_load(open(os.path.join(cdir, "generated.yaml")))
        except yaml.YAMLError:
            gen = None
        try:
            patched, applied, skipped = build_patch(orig, gen, chart_docs_for(cr, a.chart_root, orig))
        except Exception as e:                      # never crash the whole run on one odd YAML
            patched, applied, skipped = orig, [], [f"patch error: {type(e).__name__}: {e}"]
            print(f"{case} WARNING patch error -> DEFER ({type(e).__name__}: {e})")
        decision = "ACCEPT" if applied else "DEFER"
        n_acc += decision == "ACCEPT"
        d = os.path.join(dst, case); os.makedirs(d, exist_ok=True)
        yaml.safe_dump(orig, open(os.path.join(d, "original.yaml"), "w"), sort_keys=False)
        yaml.safe_dump(patched, open(os.path.join(d, "generated.yaml"), "w"), sort_keys=False)
        for f in ("initial_checkov.json",):
            if os.path.exists(os.path.join(cdir, f)):
                open(os.path.join(d, f), "w").write(open(os.path.join(cdir, f)).read())
        rec = dict(cr, condition=f"{cr.get('condition', 'baseline')}+secpatch", source=src, decision=decision,
                   output_unchanged=not applied, patch_applied=applied, patch_skipped=skipped[:50],
                   patch_skipped_count=len(skipped))
        json.dump(rec, open(os.path.join(d, "case_result.json"), "w"), indent=2)
        ids = checkov_ids(os.path.join(cdir, "initial_checkov.json"))
        json.dump(dict(auto_check_ids=ids if decision == "ACCEPT" else []),
                  open(os.path.join(d, "gate_decision.json"), "w"), indent=2)
        print(f"{case} {orig.get('kind'):<14} {decision:<6} applied {len(applied):2d}  skipped {len(skipped):3d}  "
              + "; ".join(applied[:3]))
    print(f"\n{n_acc} resources get a security-only patch; written to {dst}/")
    print(f"next: python evaluate.py {dst} --chart-root $P --out {dst}_eval")


if __name__ == "__main__":
    main()

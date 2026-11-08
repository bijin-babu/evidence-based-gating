"""Hello World test (supervisor's question): what if a "repair" throws the application away?

For N real workloads from the 150-resource sample, build a GUTTED version: same kind, name,
labels and selector, but the real containers are replaced by one hardened "Hello World"
container. Then ask: what do the scanners say, and what do gate v1 and gate v2 decide?

    python hello_world_test.py [--n 10] [--seed 3]

Expected: the scanners report FEWER findings (the gutted file looks "more secure"), so
gate v1 ACCEPTS it; gate v2's preservation check DEFERS it. Uses the real scanners
(about 1 minute per resource). Writes runs/hello_world_test.csv and the gutted YAMLs
to runs/hello_world_test/.
"""
import argparse
import csv
import copy
import glob
import os
import random

import yaml

from preserve import WORKLOAD_KINDS, pod_spec, preservation_violations
from scanners import available, scan_all

HELLO = {
    "name": "hello", "image": "busybox:1.36.1", "imagePullPolicy": "Always",
    "command": ["sh", "-c", "echo Hello World && sleep 3600"],
    "securityContext": {"allowPrivilegeEscalation": False, "readOnlyRootFilesystem": True, "privileged": False,
                        "runAsNonRoot": True, "runAsUser": 10001, "capabilities": {"drop": ["ALL"]},
                        "seccompProfile": {"type": "RuntimeDefault"}},
    "resources": {"requests": {"cpu": "10m", "memory": "16Mi"}, "limits": {"cpu": "50m", "memory": "32Mi"}},
    "livenessProbe": {"exec": {"command": ["true"]}}, "readinessProbe": {"exec": {"command": ["true"]}},
}


def gut(doc):
    g = copy.deepcopy(doc)
    ps = pod_spec(g)
    for k in list(ps):
        if k not in ("serviceAccountName",):
            del ps[k]
    ps.update({"automountServiceAccountToken": False,
               "securityContext": {"runAsNonRoot": True, "runAsUser": 10001, "seccompProfile": {"type": "RuntimeDefault"}},
               "containers": [copy.deepcopy(HELLO)]})
    return g


def counts(path, scanners):
    res, err = scan_all(path, scanners)
    return {s: len(res.get(s, [])) for s in scanners}, err


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=10)
    ap.add_argument("--seed", type=int, default=3)
    ap.add_argument("--source", default="runs/px_large_together/loop")
    a = ap.parse_args()
    pool = []
    for cdir in sorted(glob.glob(os.path.join(a.source, "case_*"))):
        d = yaml.safe_load(open(os.path.join(cdir, "original.yaml")))
        if (d or {}).get("kind") in WORKLOAD_KINDS - {"Pod"} and pod_spec(d).get("containers"):
            pool.append((os.path.basename(cdir), d))
    pick = random.Random(a.seed).sample(pool, min(a.n, len(pool)))
    scanners = available()
    os.makedirs("runs/hello_world_test", exist_ok=True)
    rows = []
    print(f"scanners: {scanners}; testing {len(pick)} workloads\n")
    for case, orig in pick:
        o_p = f"runs/hello_world_test/{case}_original.yaml"; g_p = f"runs/hello_world_test/{case}_hello.yaml"
        g = gut(orig)
        yaml.safe_dump(orig, open(o_p, "w"), sort_keys=False); yaml.safe_dump(g, open(g_p, "w"), sort_keys=False)
        before, e1 = counts(o_p, scanners); after, e2 = counts(g_p, scanners)
        no_worse = all(after[s] <= before[s] for s in scanners)
        v1 = "ACCEPT" if no_worse else "DEFER"          # loop converged + file changed are true by construction
        reasons = preservation_violations(orig, g, [orig], g_p)
        v2 = "DEFER" if reasons else v1
        row = dict(case=case, kind=orig["kind"], name=orig["metadata"].get("name"),
                   findings_before=sum(before.values()), findings_after=sum(after.values()),
                   per_scanner=" ".join(f"{s}:{before[s]}->{after[s]}" for s in scanners),
                   gate_v1=v1, gate_v2=v2, v2_reasons=" | ".join(r[:80] for r in reasons[:3]),
                   scanner_errors="; ".join(f"{k}: {v}" for k, v in {**e1, **e2}.items()))
        rows.append(row)
        print(f"{case} {row['kind']:<12} findings {row['findings_before']:>3} -> {row['findings_after']:<3} "
              f"gate v1 {v1:<6} gate v2 {v2:<6} {row['per_scanner']}")
    with open("runs/hello_world_test.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    fewer = sum(r["findings_after"] < r["findings_before"] for r in rows)
    print(f"\nSUMMARY: scanners reported fewer findings for {fewer}/{len(rows)} gutted files; "
          f"gate v1 accepted {sum(r['gate_v1'] == 'ACCEPT' for r in rows)}/{len(rows)}; "
          f"gate v2 accepted {sum(r['gate_v2'] == 'ACCEPT' for r in rows)}/{len(rows)}")
    print("saved runs/hello_world_test.csv and runs/hello_world_test/")


if __name__ == "__main__":
    main()

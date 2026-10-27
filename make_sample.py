"""Draw a reproducible random sample of resources from the LLMSecConfig test set.

By default this is a simple random sample, so resource types appear in the same
proportions as in the dataset (about 89% workloads). Use --workload-share to fix
the share of workloads instead. Pilot cases can be excluded.

    python make_sample.py --pkg ~/research/LLM_SecConFig_submission --n 50 \
        --seed 42 --exclude pilot_cases.json --out cases_50.json
"""
import argparse
import json
import os
import random

import yaml

WORKLOADS = {"Deployment", "StatefulSet", "DaemonSet", "ReplicaSet", "Job", "CronJob", "Pod"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pkg", required=True)
    ap.add_argument("--n", type=int, default=50)
    ap.add_argument("--workload-share", type=float, default=None,
                    help="optional fixed share of workloads; default is a simple random sample")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--exclude", help="JSON list of cases to leave out (e.g. the pilot)")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    pkg = os.path.abspath(os.path.expanduser(a.pkg))
    test = json.load(open(os.path.join(pkg, "fetch_artifacthub/gathered/top_1000_split_files.json")))
    excl = set()
    if a.exclude:
        excl = {(c["dataset_file"], c["configuration_index"]) for c in json.load(open(a.exclude))}
    work, other = [], []
    for item in test:
        docs = list(yaml.safe_load_all(open(os.path.join(pkg, item["files"]))))
        for idx in item["results"]:
            if (item["files"], idx) in excl:
                continue
            kind = (docs[idx] or {}).get("kind")
            (work if kind in WORKLOADS else other).append(dict(dataset_file=item["files"], configuration_index=idx, kind=kind))
    rng = random.Random(a.seed)
    if a.workload_share is None:
        pick = rng.sample(work + other, min(a.n, len(work) + len(other)))
    else:
        n_work = min(len(work), round(a.n * a.workload_share))
        pick = rng.sample(work, n_work) + rng.sample(other, min(len(other), a.n - n_work))
    rng.shuffle(pick)
    for i, c in enumerate(pick, 1):
        c["case"] = i
    json.dump(pick, open(a.out, "w"), indent=1)
    kinds = {}
    for c in pick:
        kinds[c["kind"]] = kinds.get(c["kind"], 0) + 1
    print(f"{len(pick)} cases (seed {a.seed}); available: {len(work)} workloads, {len(other)} other")
    print("kinds:", dict(sorted(kinds.items(), key=lambda x: -x[1])))


if __name__ == "__main__":
    main()

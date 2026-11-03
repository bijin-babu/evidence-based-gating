"""Build the round-4 case lists: resources whose 3-round loop had NOT converged.

    python make_round4.py            -> runs/round4_<condition>.json for each condition

Each entry points at that resource's round_3.yaml, so one more repair round
(run_iterative.py --max-iter 1) continues exactly where round 3 stopped.
"""
import glob, json, os

for c in ["checkov_only", "together", "chain"]:
    cases = []
    for cdir in sorted(glob.glob(f"runs/px_large_{c}/loop/case_*")):
        cr = json.load(open(os.path.join(cdir, "case_result.json")))
        r3 = os.path.join(cdir, "rounds", "round_3.yaml")
        if cr.get("status") == "not_converged" and os.path.exists(r3):
            cases.append(dict(case=cr["case"], dataset_file=os.path.abspath(r3), configuration_index=0))
    json.dump(cases, open(f"runs/round4_{c}.json", "w"), indent=2)
    print(f"{c:13} {len(cases):3d} resources not converged after 3 rounds -> runs/round4_{c}.json")

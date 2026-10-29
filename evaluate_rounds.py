"""Per-round evaluation: how good is the repair after round 1, 2 and 3?

Uses the YAML saved after every round by run_iterative.py (loop/case_XXX/rounds/round_N.yaml)
and scores each round with exactly the same rules as evaluate.py (majority vote, harm rules).
A case that stopped early keeps its last YAML for the later rounds.

    python evaluate_rounds.py runs/large_chain/loop --chart-root $P --out runs/large_chain_rounds
Writes <out>.csv (one row per case and round) and prints a per-round summary.
"""
import argparse, csv, glob, json, os, shutil, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from evaluate import evaluate_case  # noqa: E402
from scanners import available  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("loop_dir", help="the loop/ folder of a run_iterative.py run")
    ap.add_argument("--chart-root")
    ap.add_argument("--max-round", type=int, default=3)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    scanners = available()
    rows = []
    for cdir in sorted(glob.glob(os.path.join(a.loop_dir, "case_*"))):
        rdir = os.path.join(cdir, "rounds")
        if not os.path.isdir(rdir):
            print(f"skip {cdir}: no rounds/ folder (run made before per-round saving)"); continue
        last = None
        for k in range(1, a.max_round + 1):
            p = os.path.join(rdir, f"round_{k}.yaml")
            last = p if os.path.exists(p) else last
            if last is None:
                continue
            with tempfile.TemporaryDirectory() as tmp:
                shutil.copy(os.path.join(cdir, "original.yaml"), os.path.join(tmp, "original.yaml"))
                shutil.copy(last, os.path.join(tmp, "generated.yaml"))
                shutil.copy(os.path.join(cdir, "case_result.json"), os.path.join(tmp, "case_result.json"))
                r = evaluate_case(tmp, a.chart_root, scanners)
            r.update(case=os.path.basename(cdir), round=k)
            rows.append(r)
            print(f"{r['case']} round {k}: fixed {r['resolved_majority']}/{r['findings']} harmful={r['harmful']} size {r['size_change_pct']}%")
    if not rows:
        sys.exit("no per-round data found")
    with open(a.out + ".csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print("\nRound  fixed/total   fixed%   harmful  shrunk>=20%")
    for k in range(1, a.max_round + 1):
        rs = [r for r in rows if r["round"] == k]
        F = sum(r["findings"] for r in rs); R = sum(r["resolved_majority"] for r in rs)
        print(f"{k:>5}  {R:>4}/{F:<6} {100*R/F if F else 0:6.1f}%  {sum(r['harmful'] for r in rs):>7}  {sum(bool(r['yaml_shrunk']) for r in rs):>10}")


if __name__ == "__main__":
    main()

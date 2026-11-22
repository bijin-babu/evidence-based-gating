"""Reproducibility spot check: score a random 10 resources again from scratch and
compare with the stored scores. The scanners are deterministic, so every number
should come out identical.

    python verify/rescore_sample.py --prefix px_large --cond together --k 10
    python verify/rescore_sample.py --prefix px_large --cond baseline --k 10

It makes a small copy of the run (links only, nothing is changed), runs evaluate.py on it
the same way as the full scoring, and compares the two scoring files row by row.
"""
import argparse, csv, glob, os, random, shutil, subprocess, sys

COLS = ("findings", "resolved_majority", "harmful", "auto", "kubeconform", "modified")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--prefix", default="px_large")
    ap.add_argument("--cond", default="together")
    ap.add_argument("--k", type=int, default=10)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--chart-root", default=os.environ.get("P"))
    a = ap.parse_args()
    src = f"runs/{a.prefix}_{a.cond}"
    stored = {r["case"]: r for r in csv.DictReader(open(f"{src}_eval_cases.csv"))}
    random.seed(a.seed)
    pick = sorted(random.sample(sorted(stored), min(a.k, len(stored))))
    dst = f"runs/verify_rescore_{a.prefix}_{a.cond}"
    shutil.rmtree(dst, ignore_errors=True)
    # evaluate.py is given the folder that holds the case_* folders (gated/ for the loop runs)
    case_src = os.path.join(src, "gated") if os.path.isdir(os.path.join(src, "gated")) else src
    os.makedirs(dst)
    for c in pick:
        os.symlink(os.path.abspath(os.path.join(case_src, c)), os.path.join(dst, c))
    print(f"re-scoring {len(pick)} resources: {', '.join(pick)}")
    subprocess.run([sys.executable, "evaluate.py", dst, "--chart-root", a.chart_root, "--out", f"{dst}_eval"],
                   check=True, stdout=subprocess.DEVNULL)
    new = {r["case"]: r for r in csv.DictReader(open(f"{dst}_eval_cases.csv"))}
    diffs = []
    for c in pick:
        for col in COLS:
            if col in stored[c] and stored[c][col] != (new.get(c) or {}).get(col):
                diffs.append(f"{c} {col}: stored {stored[c][col]} / now {(new.get(c) or {}).get(col)}")
    print("\n".join(diffs) if diffs else f"IDENTICAL: all {len(pick)} resources score exactly as stored ({', '.join(COLS)})")
    with open(f"runs/verify_rescore_{a.prefix}_{a.cond}.txt", "w") as f:
        f.write(f"cases: {', '.join(pick)}\n" + ("\n".join(diffs) if diffs else "IDENTICAL\n"))
    sys.exit(1 if diffs else 0)


if __name__ == "__main__":
    main()

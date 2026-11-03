"""Combine the existing round 1-3 scores (all 150) with the new round-4 scores.

    python round4_merge.py

Round 4 = the new score for resources that got a 4th round; for all other
resources (already converged by round 3) the round-3 score is carried forward,
exactly as evaluate_rounds.py does for cases that stop early.
"""
import csv

def load(p):
    return list(csv.DictReader(open(p)))

print(f"{'condition':13} {'round':>5} {'fixed/total':>12} {'fixed%':>7} {'harmful':>8}")
out = []
for c in ["checkov_only", "together", "chain"]:
    base = load(f"runs/px_large_{c}_rounds.csv")
    new = {r["case"]: r for r in load(f"runs/px_large_{c}_rounds4.csv") if r["round"] == "4"}
    by_round = {k: [r for r in base if r["round"] == str(k)] for k in (1, 2, 3)}
    by_round[4] = [new.get(r["case"], r) for r in by_round[3]]
    for k in (1, 2, 3, 4):
        rs = by_round[k]
        F = sum(int(r["findings"]) for r in rs); R = sum(int(r["resolved_majority"]) for r in rs)
        H = sum(r["harmful"] == "True" for r in rs)
        out.append(dict(condition=c, round=k, fixed=R, findings=F, fixed_pct=round(100 * R / F, 1), harmful=H,
                        resources_with_round4=len(new) if k == 4 else ""))
        print(f"{c:13} {k:>5} {R:>5}/{F:<6} {100 * R / F:6.1f}% {H:>8}")
with open("runs/px_large_rounds_1to4.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
print("\nsaved runs/px_large_rounds_1to4.csv")

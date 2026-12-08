"""Paired Wilcoxon signed-rank tests for the report (both samples).

Each condition is compared with the baseline (UC1) on the same 150 resources.
Two per-resource outcomes are tested:
  * harmful  (0/1, from the `harmful` column)
  * fixed    (number of findings fixed, `resolved_majority`)
For the security-only patch (UC5), a resource whose patch fails
`kubeconform -strict` is deferred, so its fixed count is 0 (as in the report).

Usage (from the repository root):  python verify/wilcoxon_tests.py
"""
import csv
from scipy.stats import wilcoxon

SAMPLES = {"Sample 1 (seed 42)": "runs/px_large", "Sample 2 (seed 43)": "runs/px_large2"}
CONDITIONS = [("UC2 Checkov-only", "checkov_only"), ("UC3 Together", "together"),
              ("UC4 Chained", "chain"), ("UC5 Security-only (together)", "together_secpatch")]


def load(path, schema_checked=False):
    rows = {}
    with open(path, newline="") as f:
        for r in csv.DictReader(f):
            fixed = int(r["resolved_majority"] or 0)
            if schema_checked and r["kubeconform"] != "True":
                fixed = 0
            rows[r["case"]] = (int(r["harmful"] == "True"), fixed)
    return rows


def main():
    for label, prefix in SAMPLES.items():
        base = load(f"{prefix}_baseline_eval_cases.csv")
        cases = sorted(base)
        print(f"\n{label}")
        print(f"{'condition':30s} {'harmful':>8s} {'b/c':>7s} {'p harm':>9s} {'fixed':>6s} {'p fixed':>9s}")
        for name, cond in CONDITIONS:
            other = load(f"{prefix}_{cond}_eval_cases.csv", schema_checked=cond.endswith("secpatch"))
            assert sorted(other) == cases, f"{cond}: resources differ from the baseline"
            hb, hc = [base[c][0] for c in cases], [other[c][0] for c in cases]
            fb, fc = [base[c][1] for c in cases], [other[c][1] for c in cases]
            b = sum(x > y for x, y in zip(hb, hc))   # harmful only in the baseline
            c = sum(x < y for x, y in zip(hb, hc))   # harmful only in the condition
            p_harm = wilcoxon(hb, hc, zero_method="wilcox").pvalue
            p_fixed = wilcoxon(fb, fc, zero_method="wilcox").pvalue
            print(f"{name:30s} {sum(hc):8d} {f'{b}/{c}':>7s} {p_harm:9.2g} {sum(fc):6d} {p_fixed:9.2g}")


if __name__ == "__main__":
    main()

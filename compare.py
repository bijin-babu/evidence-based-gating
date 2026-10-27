"""Paired comparison of baseline vs gated evaluations on the same cases.

    python compare.py baseline_eval_cases.csv gated_eval_cases.csv [--out comparison]

Reports every metric for both conditions, for (1) all cases and (2) the focus
subset: cases where the Checkov-guided baseline repair did NOT fully pass.
For the paired yes/no outcome "harmful", it reports an exact McNemar test.
"""
import argparse
import csv
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from evaluate import summarise  # noqa: E402

BOOL = {"True": True, "False": False, "": None, "None": None}
INTS = {"findings", "auto", "deferred", "resolved_majority", "residual", "changed_paths", "unnecessary_changes"}


def load(path):
    rows = {}
    for r in csv.DictReader(open(path)):
        for k, v in r.items():
            if k in INTS:
                r[k] = int(v)
            elif v in BOOL:
                r[k] = BOOL[v]
        rows[r["case"]] = r
    return rows


def mcnemar_exact(b, c):
    """Two-sided exact McNemar p-value from the discordant counts b and c."""
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    p = sum(math.comb(n, i) for i in range(0, k + 1)) / 2 ** n
    return min(1.0, 2 * p)


def compare(base, gated, cases):
    b = [base[c] for c in cases]
    g = [gated[c] for c in cases]
    only_base = sum(1 for c in cases if base[c]["harmful"] and not gated[c]["harmful"])
    only_gate = sum(1 for c in cases if gated[c]["harmful"] and not base[c]["harmful"])
    return dict(n=len(cases), baseline=summarise(b), gated=summarise(g),
                harmful_paired=dict(harmful_only_in_baseline=only_base, harmful_only_in_gated=only_gate,
                                    mcnemar_exact_p=round(mcnemar_exact(only_base, only_gate), 4)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("baseline_csv")
    ap.add_argument("gated_csv")
    ap.add_argument("--out", default="comparison")
    a = ap.parse_args()
    base, gated = load(a.baseline_csv), load(a.gated_csv)
    common = sorted(set(base) & set(gated))
    focus = [c for c in common if not base[c]["checkov_full_pass"]]
    result = dict(all_cases=compare(base, gated, common),
                  focus_checkov_failed=compare(base, gated, focus) if focus else None,
                  focus_definition="cases where the Checkov-guided baseline repair did not fully pass")
    json.dump(result, open(a.out + ".json", "w"), indent=2)

    def line(label, key_path, res):
        get = lambda s: eval_path(s, key_path)
        return f"{label:<34}{str(get(res['baseline'])):>10}{str(get(res['gated'])):>10}"

    def eval_path(d, p):
        for k in p.split("."):
            d = d[k]
        return d

    metrics = [("Findings resolved (majority)", "reliability.resolved_rate_majority"),
               ("Residual findings", "reliability.residual_rate"),
               ("Checkov full pass", "reliability.checkov_full_pass_rate"),
               ("Validation success", "reliability.validation_success_rate"),
               ("Harmful-change rate", "safety.harmful_change_rate"),
               ("New misconfiguration rate", "safety.new_misconfig_rate"),
               ("Unnecessary-change rate", "safety.unnecessary_change_rate"),
               ("Risky-change rate (review)", "safety.risky_change_rate"),
               ("Configuration preservation", "safety.configuration_preservation_rate"),
               ("Automation coverage", "automation.automation_coverage"),
               ("Deferral rate", "automation.deferral_rate"),
               ("Safe automation coverage", "automation.safe_automation_coverage")]
    for title, key in (("ALL CASES", "all_cases"), ("FOCUS: CHECKOV-GUIDED REPAIR FAILED", "focus_checkov_failed")):
        res = result[key]
        if not res:
            continue
        print(f"\n{title} (n={res['n']})\n{'Metric':<34}{'Baseline':>10}{'Gated':>10}")
        for label, k in metrics:
            print(line(label, k, res))
        print("Harmful, paired:", res["harmful_paired"])


if __name__ == "__main__":
    main()

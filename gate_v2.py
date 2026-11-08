"""Gate v2 = gate v1 (scanner evidence) + preservation check (preserve.py), applied OFFLINE
to runs that already exist. No LLM calls and no scanner runs: it only re-decides which
repairs are accepted, and recomputes the metrics from the existing per-resource scores.

    python gate_v2.py --chart-root $P            # all four conditions of the 150 run
    python gate_v2.py --chart-root $P --prefix px_pilot   # the Pixtral pilot

For each condition:
    iterative conditions : v2 ACCEPTS a repair only if v1 accepted it AND it preserves the app
    baseline             : v2 = preservation check alone (baseline has no gate)
A repair that v2 defers keeps the ORIGINAL YAML, so for that resource: fixed = 0, harmful = no.

Writes (new files only, nothing existing is changed):
    runs/gatev2_<prefix>_<condition>_cases.csv   one row per resource, v1 vs v2 + reasons
    runs/gatev2_<prefix>_summary.csv             one row per condition, v1 vs v2
"""
import argparse
import re
import csv
import glob
import json
import os
from math import comb

import yaml

from preserve import LEVELS, diff_paths, disallowed_changes, preservation_violations

CONDS = ["baseline", "checkov_only", "together", "chain"]


def mcnemar_exact(b, c):
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    return min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n)


def truthy(v):
    return str(v).strip() in ("True", "true", "1")


def load_eval(prefix, cond):
    p = f"runs/{prefix}_{cond}_eval_cases.csv"
    return {r["case"]: r for r in csv.DictReader(open(p))}


def chart_docs_for(case_result, chart_root, orig):
    f = os.path.join(chart_root, case_result.get("dataset_file", "")) if chart_root else None
    if f and os.path.exists(f):
        try:
            return [d for d in yaml.safe_load_all(open(f)) if d]
        except yaml.YAMLError:
            pass
    return [orig]


def run_condition(prefix, cond, chart_root, level):
    folder = f"runs/{prefix}_{cond}" + ("" if cond == "baseline" else "/gated")
    ev = load_eval(prefix, cond)
    rows = []
    for cdir in sorted(glob.glob(os.path.join(folder, "case_*"))):
        case = os.path.basename(cdir)
        cr = json.load(open(os.path.join(cdir, "case_result.json")))
        e = ev.get(case)
        if e is None:
            continue
        orig = yaml.safe_load(open(os.path.join(cdir, "original.yaml")))
        gen_p = os.path.join(cdir, "generated.yaml")
        gen = yaml.safe_load(open(gen_p))
        v1_accept = True if cond == "baseline" else cr.get("decision") == "ACCEPT"
        changed = bool(gen) and gen != orig
        reasons = preservation_violations(orig, gen, chart_docs_for(cr, chart_root, orig), gen_p, level) \
            if (v1_accept and changed) else []
        v2_accept = v1_accept and not reasons
        harmful_v1 = truthy(e["harmful"])
        resolved_v1 = int(e["resolved_majority"])
        automated_v1 = int(e["auto"]) > 0
        safe_v1 = automated_v1 and truthy(e["modified"]) and not harmful_v1 and e["kubeconform"] != "False"
        rows.append(dict(
            case=case, kind=e["kind"], name=e["name"], findings=int(e["findings"]),
            v1_decision="ACCEPT" if v1_accept else "DEFER", v2_decision="ACCEPT" if v2_accept else "DEFER",
            v2_reasons=" | ".join(reasons),
            harmful_v1=harmful_v1, harms=e["harms"],
            harmful_v2=harmful_v1 and v2_accept,
            resolved_v1=resolved_v1, resolved_v2=resolved_v1 if v2_accept else 0,
            automated_v1=automated_v1, automated_v2=automated_v1 and v2_accept,
            safe_v1=safe_v1, safe_v2=safe_v1 and v2_accept))
    return rows


def summary(rows, which, base_harm):
    n = len(rows); F = sum(r["findings"] for r in rows)
    acc = sum(r[f"{which}_decision"] == "ACCEPT" for r in rows)
    harm = sum(r[f"harmful_{which}"] for r in rows)
    harm_by_case = {r["case"]: r[f"harmful_{which}"] for r in rows}
    b = sum(base_harm.get(k, False) and not v for k, v in harm_by_case.items())
    c = sum(v and not base_harm.get(k, False) for k, v in harm_by_case.items())
    return dict(resources=n, findings=F, fixed=sum(r[f"resolved_{which}"] for r in rows),
                fixed_pct=round(100 * sum(r[f"resolved_{which}"] for r in rows) / F, 1) if F else 0,
                deferred=n - acc, accepted=acc, harmful=harm,
                harmful_pct=round(100 * harm / n, 1) if n else 0,
                harmful_among_accepted_pct=round(100 * harm / acc, 1) if acc else 0.0,
                safe_automated=sum(r[f"safe_{which}"] for r in rows),
                harm_only_baseline=b, harm_only_this=c, mcnemar_p=round(mcnemar_exact(b, c), 4))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--chart-root", default=os.environ.get("P"), help="LLMSecConfig folder (for RBAC check)")
    ap.add_argument("--prefix", default="px_large")
    ap.add_argument("--level", choices=list(LEVELS) + ["all"], default="all",
                    help="strictness of the preservation check (default: run all three)")
    a = ap.parse_args()
    levels = LEVELS if a.level == "all" else [a.level]
    all_rows = []
    for level in levels:
        print(f"\n=== preservation level: {level.upper()} ===")
        all_rows += run_level(a, level)
    with open(f"runs/gatev2_{a.prefix}_summary.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(all_rows[0])); w.writeheader(); w.writerows(all_rows)
    print(f"\nsaved runs/gatev2_{a.prefix}_summary.csv and runs/gatev2_{a.prefix}_<condition>[_<level>]_cases.csv")
    print("(the file without a level suffix is the STANDARD level, used by deploy_check.py --gate v2)")


def run_level(a, level):
    out_rows, results = [], {}
    for cond in CONDS:
        if not os.path.exists(f"runs/{a.prefix}_{cond}_eval_cases.csv"):
            print(f"skip {cond}: no eval file"); continue
        rows = run_condition(a.prefix, cond, a.chart_root, level)
        results[cond] = rows
        names = [f"runs/gatev2_{a.prefix}_{cond}_{level}_cases.csv"]
        if level == "standard":
            names.append(f"runs/gatev2_{a.prefix}_{cond}_cases.csv")
        for name in names:
            with open(name, "w", newline="") as f:
                w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    base_harm = {r["case"]: r["harmful_v1"] for r in results.get("baseline", [])}
    print(f"\n{'condition':13} {'gate':4} {'fixed%':>7} {'harmful':>8} {'harm%':>6} {'deferred':>8} "
          f"{'accepted':>8} {'harm|acc%':>9} {'safe':>5} {'McNemar p':>10}")
    for cond, rows in results.items():
        for which in ("v1", "v2"):
            s = summary(rows, which, base_harm)
            label = ("none" if which == "v1" else "v2*") if cond == "baseline" else which
            out_rows.append(dict(level=level, condition=cond, gate=label, **s))
            p = "–" if (cond == "baseline" and which == "v1") else f"{s['mcnemar_p']:.4f}"
            print(f"{cond:13} {label:4} {s['fixed_pct']:6.1f}% {s['harmful']:8d} {s['harmful_pct']:5.1f}% "
                  f"{s['deferred']:8d} {s['accepted']:8d} {s['harmful_among_accepted_pct']:8.1f}% "
                  f"{s['safe_automated']:5d} {p:>10}")
    print("\n* baseline v2 = preservation check alone on the baseline repairs (no scanner loop)")
    print("Top reasons gate v2 deferred a repair that gate v1 accepted:")
    from collections import Counter
    for cond, rows in results.items():
        cnt = Counter(x.split(":")[0] for r in rows if r["v1_decision"] == "ACCEPT" and r["v2_decision"] == "DEFER"
                      for x in r["v2_reasons"].split(" | ") if x)
        print(f"  {cond:13} " + ", ".join(f"{k} ({v})" for k, v in cnt.most_common(6)))
    other = Counter(re.sub(r"\[\d+\]", "[]", p.split(" (+")[0])
                    for rows in results.values() for r in rows if r["v1_decision"] == "ACCEPT"
                    for x in r["v2_reasons"].split(" | ") if x.startswith("P1 changed outside")
                    for p in x.split(": ", 1)[1].split(", "))
    if other:
        print("Most common 'changed outside security settings' paths: "
              + ", ".join(f"{k} ({v})" for k, v in other.most_common(6)))
    return out_rows


if __name__ == "__main__":
    main()

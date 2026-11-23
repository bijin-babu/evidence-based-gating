"""Independent recount and consistency checks for one run.

Recomputes the headline numbers straight from the per-resource files (not from the Excel
or the earlier summaries), checks that every folder is complete, and compares with the
numbers reported so far. Writes runs/verification_<prefix>.md.

    python verify/verify_results.py                       # first 150 (px_large), compares with reported numbers
    python verify/verify_results.py --prefix px_large2    # second sample (no reported numbers yet)
    python verify/verify_results.py --prefix px_large2 --other px_large   # + no overlap between samples
"""
import argparse, csv, glob, json, os, re, sys
from math import comb

import yaml

CONDS = [("baseline", "UC1"), ("checkov_only", "UC2"), ("together", "UC3"), ("chain", "UC4")]
ALLOWED = re.compile(r"(securityContext|resources|livenessProbe|readinessProbe|startupProbe|imagePullPolicy|"
                     r"hostNetwork|hostPID|hostIPC|automountServiceAccountToken|annotations)")

# numbers reported so far for the first 150 (Excel week 9 / review scripts)
REPORTED = {
    "px_large": {
        "baseline": dict(fixed_pct=78.7, harmful=61, deferred=0, safe_pct=54.7, harm_among_acc=40.7),
        "checkov_only": dict(fixed_pct=67.2, harmful=55, deferred=33, harm_among_acc=47.0),
        "together": dict(fixed_pct=31.9, harmful=29, deferred=84, harm_among_acc=43.9),
        "chain": dict(fixed_pct=29.9, harmful=26, deferred=88, harm_among_acc=41.9),
        "together_secpatch": dict(fixed_pct=70.2, harmful=0, accepted=137,
                                  schema_fixed_pct=65.5, schema_accepted=131),
        "baseline_secpatch": dict(schema_fixed_pct=57.4, schema_accepted=128, harmful=0),   # after the metadata fix (22 Nov); was 57.0 / 127
        "checkov_only_secpatch": dict(schema_fixed_pct=66.4, schema_accepted=130, harmful=0),
        "chain_secpatch": dict(schema_fixed_pct=64.2, schema_accepted=125, harmful=0),
    }
}

T = lambda v: str(v).strip() in ("True", "true", "1")
lines, problems = [], []


def say(s=""):
    print(s); lines.append(s)


def check(ok, msg):
    say(("  OK    " if ok else "  FAIL  ") + msg)
    if not ok:
        problems.append(msg)


def mcnemar(b, c):
    n = b + c
    return 1.0 if n == 0 else min(1.0, 2 * sum(comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n)


def load_csv(p):
    return list(csv.DictReader(open(p))) if os.path.exists(p) else None


def case_dirs(prefix, cond):
    base = f"runs/{prefix}_{cond}"
    if cond == "baseline" or cond.endswith("_secpatch"):
        return base, sorted(glob.glob(f"{base}/case_*"))
    return base, sorted(glob.glob(f"{base}/gated/case_*"))


def resource_id(cdir):
    cr = json.load(open(os.path.join(cdir, "case_result.json")))
    o = yaml.safe_load(open(os.path.join(cdir, "original.yaml"))) or {}
    m = o.get("metadata") or {}
    return f"{cr.get('dataset_file', '?')}|{o.get('kind')}|{m.get('namespace', '')}|{m.get('name')}"


def folder_checks(prefix, cond, n_expected):
    base, dirs = case_dirs(prefix, cond)
    check(len(dirs) == n_expected, f"{cond}: {len(dirs)} resource folders (expected {n_expected})")
    missing, errors, bad_yaml = [], [], []
    for d in dirs:
        for f in ("case_result.json", "original.yaml", "generated.yaml"):
            if not os.path.exists(os.path.join(d, f)):
                missing.append(f"{os.path.basename(d)}/{f}")
        try:
            if json.load(open(os.path.join(d, "case_result.json"))).get("status") == "error":
                errors.append(os.path.basename(d))
        except Exception:
            pass
        try:
            yaml.safe_load(open(os.path.join(d, "original.yaml")))
        except Exception:
            bad_yaml.append(os.path.basename(d))
    check(not missing, f"{cond}: all files present" + (f" - missing {missing[:5]}" if missing else ""))
    check(not errors, f"{cond}: no API-error results" + (f" - {errors[:5]}" if errors else ""))
    check(not bad_yaml, f"{cond}: every original.yaml parses" + (f" - {bad_yaml[:5]}" if bad_yaml else ""))
    if cond not in ("baseline",) and not cond.endswith("_secpatch"):
        loops = glob.glob(f"{base}/loop/case_*")
        check(len(loops) == len(dirs), f"{cond}: loop folders {len(loops)} = gated folders {len(dirs)}")
    return dirs


def recount(prefix, cond, dirs):
    rows = load_csv(f"runs/{prefix}_{cond}_eval_cases.csv")
    if rows is None:
        check(False, f"{cond}: runs/{prefix}_{cond}_eval_cases.csv not found (scoring not run yet?)")
        return None
    ids = [r["case"] for r in rows]
    check(len(ids) == len(set(ids)), f"{cond}: no duplicate rows in the scoring file")
    check(set(ids) == {os.path.basename(d) for d in dirs}, f"{cond}: scoring file covers exactly the result folders")
    F = sum(int(r["findings"]) for r in rows)
    fixed = sum(int(r["resolved_majority"]) for r in rows)
    acc = [r for r in rows if int(r["auto"]) > 0]
    harm = sum(T(r["harmful"]) for r in rows)
    harm_acc = sum(T(r["harmful"]) for r in acc)
    check(harm == harm_acc, f"{cond}: every harmful resource is an accepted one ({harm_acc}/{harm})")
    safe = sum(int(r["auto"]) > 0 and T(r["modified"]) and not T(r["harmful"]) and r["kubeconform"] != "False"
               for r in rows)
    sch = [r for r in acc if r["kubeconform"] != "False"]
    out = dict(resources=len(rows), findings=F, fixed=fixed, fixed_pct=round(100 * fixed / F, 1) if F else 0,
               accepted=len(acc), deferred=len(rows) - len(acc), harmful=harm,
               harm_among_acc=round(100 * harm / len(acc), 1) if acc else 0.0,
               safe=safe, safe_pct=round(100 * safe / len(rows), 1) if rows else 0,
               valid_pct=round(100 * sum(r["kubeconform"] != "False" for r in rows) / len(rows), 1),
               schema_accepted=len(sch),
               schema_fixed_pct=round(100 * sum(int(r["resolved_majority"]) for r in sch) / F, 1) if F else 0,
               harm_by_case={r["case"]: T(r["harmful"]) for r in rows})
    # gate decision on disk agrees with the scoring file
    if cond != "baseline":
        disagree = []
        auto = {r["case"]: int(r["auto"]) > 0 for r in rows}
        for d in dirs:
            dec = json.load(open(os.path.join(d, "case_result.json"))).get("decision")
            if dec in ("ACCEPT", "DEFER") and (dec == "ACCEPT") != auto.get(os.path.basename(d)):
                disagree.append(os.path.basename(d))
        check(not disagree, f"{cond}: ACCEPT/DEFER on disk matches the scoring file"
              + (f" - differs for {disagree[:5]}" if disagree else ""))
    return out


def secpatch_paths_check(prefix, cond):
    dirs = sorted(glob.glob(f"runs/{prefix}_{cond}_secpatch/case_*"))
    if not dirs:
        return
    sys.path.insert(0, os.getcwd())
    from preserve import diff_paths, get_path
    bad = []
    for d in dirs:
        o = yaml.safe_load(open(os.path.join(d, "original.yaml")))
        g = yaml.safe_load(open(os.path.join(d, "generated.yaml")))
        for p in diff_paths(o, g):
            if ALLOWED.search(p):
                continue
            # a pod template that had no metadata may get one that holds ONLY the added
            # seccomp/AppArmor annotations: that is a security setting, not a side change
            if p.endswith(".metadata") and get_path(o, p) is None:
                added = get_path(g, p)
                if isinstance(added, dict) and set(added) == {"annotations"}:
                    continue
            bad.append(f"{os.path.basename(d)}: {p}")
    check(not bad, f"{cond}_secpatch: every patched YAML differs from its original ONLY in security settings"
          + (f" - {bad[:5]}" if bad else f" ({len(dirs)} resources)"))


def compare(prefix, cond, got):
    exp = REPORTED.get(prefix, {}).get(cond)
    if not exp or not got:
        return
    for k, v in exp.items():
        g = got.get(k)
        ok = g is not None and (abs(g - v) <= 0.1 if isinstance(v, float) else g == v)
        check(ok, f"{cond}: {k} recount {g} vs reported {v}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--prefix", default="px_large")
    ap.add_argument("--n", type=int, default=150)
    ap.add_argument("--other", help="another run prefix that must share NO resources with this one")
    a = ap.parse_args()
    say(f"# Verification of run '{a.prefix}'\n")
    results = {}
    for cond, uc in CONDS:
        if not os.path.isdir(f"runs/{a.prefix}_{cond}"):
            say(f"\n## {uc} {cond}: not run yet - skipped"); continue
        say(f"\n## {uc} {cond}")
        dirs = folder_checks(a.prefix, cond, a.n)
        results[cond] = recount(a.prefix, cond, dirs)
        compare(a.prefix, cond, results[cond])
    for cond, _ in CONDS:
        sp = f"{cond}_secpatch"
        if not os.path.isdir(f"runs/{a.prefix}_{sp}"):
            continue
        say(f"\n## UC5 security-only patch on {cond} proposals")
        dirs = folder_checks(a.prefix, sp, a.n)
        results[sp] = recount(a.prefix, sp, dirs)
        if results[sp]:
            check(results[sp]["harmful"] == 0, f"{sp}: 0 harmful")
        secpatch_paths_check(a.prefix, cond)
        compare(a.prefix, sp, results[sp])

    say("\n## Paired comparison with UC1 (harmful, exact McNemar)")
    base = (results.get("baseline") or {}).get("harm_by_case")
    if base:
        for cond, r in results.items():
            if cond == "baseline" or not r:
                continue
            hb = r["harm_by_case"]
            check(set(hb) == set(base), f"{cond}: same resources as UC1 (paired)")
            b = sum(base[k] and not hb.get(k, False) for k in base)
            c = sum(hb.get(k, False) and not base[k] for k in base)
            say(f"  {cond:<24} harmful only in UC1 = {b:3d}, only here = {c:3d}, p = {mcnemar(b, c):.4g}")

    if a.other:
        say(f"\n## No overlap with run '{a.other}'")
        mine = {resource_id(d) for d in case_dirs(a.prefix, "baseline")[1]}
        other = {resource_id(d) for d in case_dirs(a.other, "baseline")[1]}
        both = mine & other
        check(not both, f"{len(both)} resources appear in both samples" + (f": {sorted(both)[:3]}" if both else ""))

    say("\n## Recounted numbers")
    say("| condition | resources | findings | fixed % | accepted | deferred | harmful | harmful among accepted % "
        "| safe automated % | valid % | fixed % (schema-checked) |")
    say("|---|---|---|---|---|---|---|---|---|---|---|")
    for cond, r in results.items():
        if r:
            say(f"| {cond} | {r['resources']} | {r['findings']} | {r['fixed_pct']} | {r['accepted']} | {r['deferred']} "
                f"| {r['harmful']} | {r['harm_among_acc']} | {r['safe_pct']} | {r['valid_pct']} | {r['schema_fixed_pct']} |")
    say(f"\n**{len(problems)} problem(s) found.**" if problems else "\n**All checks passed.**")
    out = f"runs/verification_{a.prefix}.md"
    open(out, "w").write("\n".join(lines) + "\n")
    print(f"\nsaved {out}")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()

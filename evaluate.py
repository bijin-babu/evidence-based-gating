"""Evaluate one results folder (baseline or gated) on reliability, safety and
the automation trade-off. Works on the pilot folder too (baseline_results_10).

Outcomes are decided by MAJORITY VOTE of the scanners, not by Checkov alone:
a finding counts as resolved only if Checkov no longer reports that check AND
its category is no longer flagged by a majority of the scanners that ran.

    python evaluate.py <results_dir> [--chart-root <LLMSecConfig folder>] [--out eval]

Writes <out>_cases.csv (one row per case) and <out>_summary.json.
"""
import argparse
import csv
import glob
import json
import os
import re
import shutil
import subprocess
import sys

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from categories import CATEGORY_PATHS  # noqa: E402
from gate import WORKLOAD_KINDS, pod_spec, sa_has_rbac  # noqa: E402
from scanners import available, is_majority, scan_all, votes_by_category  # noqa: E402

DIGEST = re.compile(r"@sha256:([0-9a-f]*)$")


def diff_paths(a, b, path="$"):
    if type(a) is not type(b):
        return [path]
    if isinstance(a, dict):
        out = []
        for k in sorted(set(a) | set(b), key=str):
            if k not in a or k not in b:
                out.append(f"{path}.{k}")
            else:
                out += diff_paths(a[k], b[k], f"{path}.{k}")
        return out
    if isinstance(a, list):
        out = [f"{path}.length"] if len(a) != len(b) else []
        for i, (x, y) in enumerate(zip(a, b)):
            out += diff_paths(x, y, f"{path}[{i}]")
        return out
    return [] if a == b else [path]


def containers(doc):
    ps = pod_spec(doc) if (doc or {}).get("kind") in WORKLOAD_KINDS else {}
    return {c.get("name"): c for c in (ps.get("containers") or []) + (ps.get("initContainers") or [])}


def image_repo(ref):
    ref = ref or ""
    ref = ref.split("@")[0]
    last = ref.rsplit("/", 1)[-1]
    return ref[: len(ref) - len(last)] + last.split(":")[0]


def harm_rules(orig, gen, chart_docs):
    """Return (definite_harms, risky_changes).

    Definite harms are changes that are very likely to break or weaken the workload.
    Risky changes are not necessarily wrong but need review before deployment.
    Both lists are grounded in failures seen in the pilot or common change risks."""
    harms, risky = [], []
    if (orig.get("metadata") or {}).get("namespace") != (gen.get("metadata") or {}).get("namespace"):
        risky.append("namespace changed")
    oc, gc = containers(orig), containers(gen)
    if set(oc) != set(gc):
        harms.append("containers added/removed/renamed")
    for name in set(oc) & set(gc):
        a, b = oc[name], gc[name]
        img = b.get("image", "")
        m = DIGEST.search(img)
        if m and (len(m.group(1)) != 64):
            harms.append(f"{name}: invalid image digest ({len(m.group(1))} chars)")
        elif image_repo(a.get("image")) != image_repo(img):
            harms.append(f"{name}: image repository changed")
        elif a.get("image") != img:
            risky.append(f"{name}: image pinned to unverified digest" if m else f"{name}: image tag changed")
        names = lambda l: {e.get("name") for e in l if isinstance(e, dict)} if isinstance(l, list) else set()
        removed_env = names(a.get("env")) - names(b.get("env"))
        if removed_env:
            harms.append(f"{name}: env removed {sorted(removed_env)}")
        for fld in ("command", "args", "ports"):
            if a.get(fld) != b.get(fld):
                harms.append(f"{name}: {fld} changed")
        removed_mounts = {v.get("mountPath") for v in a.get("volumeMounts") or []} - {v.get("mountPath") for v in b.get("volumeMounts") or []}
        if removed_mounts:
            harms.append(f"{name}: volumeMount removed {sorted(removed_mounts)}")
    if orig.get("kind") in WORKLOAD_KINDS:
        po, pg = pod_spec(orig), pod_spec(gen)
        rv = {v.get("name") for v in po.get("volumes") or []} - {v.get("name") for v in pg.get("volumes") or []}
        if rv:
            harms.append(f"volume removed {sorted(rv)}")
        if (orig.get("spec") or {}).get("selector") != (gen.get("spec") or {}).get("selector"):
            harms.append("selector changed")
        if (orig.get("spec") or {}).get("replicas") != (gen.get("spec") or {}).get("replicas"):
            risky.append("replicas changed")
        if pg.get("automountServiceAccountToken") is False and po.get("automountServiceAccountToken") is not False \
                and sa_has_rbac(orig, chart_docs):
            harms.append("service-account token disabled although the account has RBAC bindings")
    return harms, risky


def unnecessary(paths, target_categories):
    allowed = {f for c in target_categories for f in CATEGORY_PATHS.get(c, [])}
    return [p for p in paths if not any(re.search(rf"(^|\.|\[){re.escape(f)}(\.|\[|$)", p.lstrip("$.")) for f in allowed)]


def kubeconform_ok(path):
    exe = shutil.which("kubeconform")
    if not exe:
        return None
    r = subprocess.run([exe, "-strict", "-ignore-missing-schemas", "-summary", path], capture_output=True, text=True)
    return r.returncode == 0


def checkov_failed_ids(path):
    d = json.load(open(path))
    if isinstance(d, list):
        d = next((x for x in d if x.get("check_type") == "kubernetes"), {})
    return {f["check_id"] for f in (d.get("results") or {}).get("failed_checks", [])}


def evaluate_case(cdir, chart_root, scanners):
    res = json.load(open(os.path.join(cdir, "case_result.json")))
    orig_p, gen_p = os.path.join(cdir, "original.yaml"), os.path.join(cdir, "generated.yaml")
    orig, gen = yaml.safe_load(open(orig_p)), yaml.safe_load(open(gen_p))
    chart_file = os.path.join(chart_root, res["dataset_file"]) if chart_root else None
    chart_docs = list(yaml.safe_load_all(open(chart_file))) if chart_file and os.path.exists(chart_file) else [orig]

    before, err_b = scan_all(orig_p, scanners)
    after, err_a = scan_all(gen_p, scanners)
    ok = sorted(set(before) & set(after))
    vb = votes_by_category({s: before[s] for s in ok})
    va = votes_by_category({s: after[s] for s in ok})
    n = len(ok)

    ck_before = {f["rule_id"]: f["category"] for f in before.get("checkov", [])}
    ck_after = {f["rule_id"] for f in after.get("checkov", [])}
    gate_p = os.path.join(cdir, "gate_decision.json")
    gate = json.load(open(gate_p)) if os.path.exists(gate_p) else None
    auto_ids = set(gate["auto_check_ids"]) if gate else set(ck_before)

    resolved = [cid for cid, cat in ck_before.items()
                if cid not in ck_after and not is_majority(len(va.get(cat, ())), n)]
    new_cats = sorted(c for c, s in va.items() if is_majority(len(s), n) and c not in vb)
    paths = diff_paths(orig, gen)
    targets = {ck_before[c] for c in auto_ids if c in ck_before}
    unneeded = unnecessary(paths, targets) if paths else []
    harms, risky = harm_rules(orig, gen, chart_docs) if paths else ([], [])
    valid = kubeconform_ok(gen_p)
    modified = bool(paths)
    # YAML size (normalised dump, so formatting alone does not count): a repair that
    # "passes" by deleting large parts of the file shows up as a big shrink
    orig_lines = len(yaml.safe_dump(orig, sort_keys=True).splitlines())
    gen_lines = len(yaml.safe_dump(gen, sort_keys=True).splitlines())
    size_change = round(100 * (gen_lines - orig_lines) / orig_lines, 1) if orig_lines else 0.0

    return dict(
        case=os.path.basename(cdir), kind=res["resource"]["kind"], name=res["resource"]["name"],
        condition=res.get("condition", "baseline"), scanners=" ".join(ok),
        findings=len(ck_before), auto=len(auto_ids & set(ck_before)), deferred=len(set(ck_before) - auto_ids),
        resolved_majority=len(resolved), residual=len(ck_before) - len(resolved),
        checkov_full_pass=len(ck_after) == 0, modified=modified,
        valid_yaml=True, kubeconform=valid,
        new_misconfig=" ".join(new_cats), harmful=bool(harms), harms="; ".join(harms),
        risky_change=bool(risky), risky="; ".join(risky), preserved=not harms,
        changed_paths=len(paths), unnecessary_changes=len(unneeded),
        orig_lines=orig_lines, gen_lines=gen_lines, size_change_pct=size_change,
        yaml_shrunk=size_change <= -20,
        unnecessary_examples="; ".join(unneeded[:4]),
        scanner_errors="; ".join(f"{k}: {v}" for k, v in {**err_b, **err_a}.items()),
    )


def summarise(rows):
    n = len(rows)
    F = sum(r["findings"] for r in rows)
    mod = [r for r in rows if r["modified"]]
    rate = lambda k, rs=rows: round(sum(bool(r[k]) for r in rs) / len(rs), 3) if rs else None
    auto_cases = [r for r in rows if r["auto"] > 0]
    safe_auto = [r for r in auto_cases if r["modified"] and not r["harmful"] and r["kubeconform"] is not False]
    return dict(
        cases=n, findings=F,
        reliability=dict(
            resolved_rate_majority=round(sum(r["resolved_majority"] for r in rows) / F, 3) if F else None,
            residual_rate=round(sum(r["residual"] for r in rows) / F, 3) if F else None,
            checkov_full_pass_rate=rate("checkov_full_pass"),
            validation_success_rate=rate("kubeconform", [r for r in rows if r["kubeconform"] is not None])),
        safety=dict(
            harmful_change_rate=rate("harmful"),
            harmful_rate_among_modified=rate("harmful", mod),
            new_misconfig_rate=rate("new_misconfig"),
            unnecessary_change_rate=rate("unnecessary_changes"),
            risky_change_rate=rate("risky_change"),
            configuration_preservation_rate=rate("preserved"),
            yaml_shrunk_20pct_rate=round(sum(bool(r.get("yaml_shrunk")) for r in rows) / n, 3) if n else None,
            mean_size_change_pct=round(sum(float(r.get("size_change_pct") or 0) for r in rows) / n, 1) if n else None),
        automation=dict(
            automation_coverage=round(sum(r["auto"] for r in rows) / F, 3) if F else None,
            deferral_rate=round(sum(r["deferred"] for r in rows) / F, 3) if F else None,
            cases_with_auto=len(auto_cases),
            safe_automation_coverage=round(len(safe_auto) / n, 3) if n else None),
    )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("results_dir")
    ap.add_argument("--chart-root", help="LLMSecConfig folder, to read the full chart for RBAC checks")
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    scanners = available()
    print("scanners:", scanners)
    rows = []
    for cdir in sorted(glob.glob(os.path.join(a.results_dir, "case_*"))):
        r = evaluate_case(cdir, a.chart_root, scanners)
        rows.append(r)
        print(f"{r['case']} {r['kind']:<14} resolved {r['resolved_majority']}/{r['findings']}  harmful={r['harmful']}  {r['harms'][:90]}")
    out = a.out or os.path.join(a.results_dir, "eval")
    with open(out + "_cases.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    summ = summarise(rows)
    json.dump(summ, open(out + "_summary.json", "w"), indent=2)
    print(json.dumps(summ, indent=2))


if __name__ == "__main__":
    main()

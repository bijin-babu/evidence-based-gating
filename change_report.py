"""Change history report for developers: for every resource, what the LLM changed,
round by round, why the gate accepted or deferred it, and which changes are safe
security settings vs changes that need a human to look at them.

    python change_report.py runs/px_large_together --chart-root $P
    python change_report.py runs/px_large_together --cases case_021,case_049

Reads the 'loop' folder (what the LLM proposed - shown even when the gate deferred it,
so a developer can still apply the safe parts by hand). Writes Markdown files to
reports/<run name>/ : one per resource + index.md. Open them in VS Code (Ctrl+Shift+V).
"""
import argparse
import difflib
import glob
import json
import os

import yaml

from preserve import ALLOWED_KEYS, disallowed_changes, diff_paths, preservation_violations, _ALLOWED


def dump(doc):
    return yaml.safe_dump(doc, sort_keys=False, default_flow_style=False).splitlines()


def udiff(a, b, la, lb):
    d = list(difflib.unified_diff(dump(a), dump(b), la, lb, lineterm="", n=2))
    return "\n".join(d) if d else "(no change)"


def chart_docs_for(cr, chart_root, orig):
    f = os.path.join(chart_root, cr.get("dataset_file", "")) if chart_root else None
    if f and os.path.exists(f):
        try:
            return [d for d in yaml.safe_load_all(open(f)) if d]
        except yaml.YAMLError:
            pass
    return [orig]


def report_case(cdir, chart_root, title):
    cr = json.load(open(os.path.join(cdir, "case_result.json")))
    orig = yaml.safe_load(open(os.path.join(cdir, "original.yaml")))
    gen_p = os.path.join(cdir, "generated.yaml")
    gen = yaml.safe_load(open(gen_p))
    kind, name = (orig or {}).get("kind"), ((orig or {}).get("metadata") or {}).get("name")
    v1 = cr.get("decision", "ACCEPT (baseline has no gate)")
    v2_reasons = preservation_violations(orig, gen, chart_docs_for(cr, chart_root, orig), gen_p) if gen != orig else []
    v2 = "DEFER" if (str(v1).startswith("DEFER") or v2_reasons) else "ACCEPT"

    L = [f"# {os.path.basename(cdir)} · {kind} `{name}`", f"*{title}*", ""]
    L += ["## Decision", "", "| Gate | Decision | Why |", "|---|---|---|"]
    if "status" in cr:
        why1 = (f"loop {cr['status']}; file changed: {not cr.get('output_unchanged', False)}; "
                f"no scanner worse: {cr.get('no_scanner_worse')}")
    else:
        why1 = "baseline applies every repair"
    L.append(f"| v1 (scanner evidence) | **{v1}** | {why1} |")
    L.append(f"| v2 (+ preservation, standard level) | **{v2}** | " + ("<br>".join(v2_reasons) if v2_reasons else
             ("deferred by v1" if v2 == "DEFER" else "only security settings changed")) + " |")
    L.append("")

    if "patch_applied" in cr:
        L += ["## Security-only patch", "", "**Applied (security settings taken from the LLM's proposal):**", ""]
        L += [f"- {x}" for x in cr["patch_applied"]] or ["- nothing – no security change to take, original kept"]
        L += ["", f"**Skipped – proposed by the LLM but NOT applied ({cr.get('patch_skipped_count', 0)}):** "
              "review these by hand if they are needed", ""]
        L += [f"- `{x}`" for x in cr.get("patch_skipped", [])] or ["- none"]
        L.append("")
    if cr.get("findings_start"):
        L += ["## Findings per scanner", "", "| Scanner | Before | After |", "|---|---|---|"]
        for s in cr["findings_start"]:
            L.append(f"| {s} | {cr['findings_start'][s]} | {cr.get('findings_end', {}).get(s, '–')} |")
        L.append("")
    it_p = os.path.join(cdir, "iterations.json")
    if os.path.exists(it_p):
        its = json.load(open(it_p))
        L += ["## Rounds", "", "| Round | Findings (total) | Per scanner | YAML changed |", "|---|---|---|---|"]
        for t in its:
            per = ", ".join(f"{k} {v}" for k, v in (t.get("findings") or {}).items())
            L.append(f"| {t.get('iteration')} | {t.get('total')} | {per} | {t.get('changed', '–')} |")
        L.append("")

    paths = diff_paths(orig, gen)
    bad = {p for _, p in disallowed_changes(orig, gen, "standard")}
    soft = {p for _, p in disallowed_changes(orig, gen, "strict")} - bad
    if any(r.startswith("P2") for r in v2_reasons):
        bad |= {p for p in paths if p.endswith("automountServiceAccountToken")}
    if paths:
        L += ["## What changed", "", "| Path | Type |", "|---|---|"]
        for p in paths[:60]:
            L.append(f"| `{p}` | " + ("⚠️ **not a security setting – blocks gate v2**" if p in bad else
                     "review: allowed at standard level (namespace / image tag / labels)" if p in soft else
                     "security setting") + " |")
        if len(paths) > 60:
            L.append(f"| … {len(paths) - 60} more | |")
        L.append("")
    L += ["## Full change (original → proposed)", "", "```diff", udiff(orig, gen, "original.yaml", "proposed.yaml"), "```", ""]

    rdir = os.path.join(cdir, "rounds")
    rounds = sorted(glob.glob(os.path.join(rdir, "round_*.yaml")), key=lambda p: int(p.rsplit("_", 1)[1].split(".")[0]))
    if len(rounds) > 1:
        L += ["## Change history, round by round", ""]
        for a, b in zip(rounds, rounds[1:]):
            ra, rb = os.path.basename(a)[:-5], os.path.basename(b)[:-5]
            L += [f"<details><summary>{ra} → {rb}</summary>", "", "```diff",
                  udiff(yaml.safe_load(open(a)), yaml.safe_load(open(b)), ra, rb), "```", "</details>", ""]
    summary = dict(case=os.path.basename(cdir), kind=kind, name=name, v1=str(v1).split()[0], v2=v2,
                   changes=len(paths), flagged=len(bad), reason=(v2_reasons[0][:70] if v2_reasons else ""))
    return "\n".join(L), summary


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("run_dir", help="e.g. runs/px_large_together or runs/px_large_baseline")
    ap.add_argument("--chart-root", default=os.environ.get("P"))
    ap.add_argument("--cases", help="comma-separated, e.g. case_021,case_049 (default: all)")
    ap.add_argument("--out", default="reports")
    a = ap.parse_args()
    src = os.path.join(a.run_dir, "loop") if os.path.isdir(os.path.join(a.run_dir, "loop")) else a.run_dir
    run = os.path.basename(a.run_dir.rstrip("/"))
    out = os.path.join(a.out, run); os.makedirs(out, exist_ok=True)
    want = set(a.cases.split(",")) if a.cases else None
    rows = []
    for cdir in sorted(glob.glob(os.path.join(src, "case_*"))):
        if want and os.path.basename(cdir) not in want:
            continue
        md, s = report_case(cdir, a.chart_root, f"{run} · proposed repair from {os.path.basename(src)}/")
        open(os.path.join(out, s["case"] + ".md"), "w").write(md)
        rows.append(s)
    idx = [f"# Change reports · {run}", "",
           f"Allowed (security settings): {', '.join(ALLOWED_KEYS)}. Anything else is flagged for review.", "",
           "| Case | Kind | Name | Gate v1 | Gate v2 | Changes | Flagged | First v2 reason |", "|---|---|---|---|---|---|---|---|"]
    for r in rows:
        idx.append(f"| [{r['case']}]({r['case']}.md) | {r['kind']} | {r['name']} | {r['v1']} | {r['v2']} | "
                   f"{r['changes']} | {r['flagged']} | {r['reason']} |")
    open(os.path.join(out, "index.md"), "w").write("\n".join(idx) + "\n")
    print(f"wrote {len(rows)} reports + index.md to {out}/")


if __name__ == "__main__":
    main()

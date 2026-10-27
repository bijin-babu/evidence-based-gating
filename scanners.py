"""Run Checkov, Kubescape, Trivy and (optionally) KICS on one YAML file and
return their failed findings in a common format.

Every finding is a dict: scanner, rule_id, title, severity, category.
Scanners that are not installed are skipped and reported, so the kit still runs
with a subset (majority is then taken over the scanners that actually ran).
"""
import json
import os
import shutil
import subprocess
import tempfile

from categories import categorize

TIMEOUT = 300


def _run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, timeout=TIMEOUT)


def run_checkov(path):
    out = _run(["checkov", "-f", path, "--framework", "kubernetes", "-o", "json", "--compact", "--quiet"])
    data = json.loads(out.stdout or "{}")
    if isinstance(data, list):  # several check types
        data = next((d for d in data if d.get("check_type") == "kubernetes"), {})
    failed = (data.get("results") or {}).get("failed_checks", []) if data else []
    return [dict(scanner="checkov", rule_id=f["check_id"], title=f.get("check_name", ""),
                 severity=f.get("severity"), category=categorize("checkov", f["check_id"], f.get("check_name", "")))
            for f in failed]


def run_kubescape(path):
    exe = shutil.which("kubescape")
    data = None
    for _attempt in range(2):   # kubescape occasionally writes an empty report; retry once
        with tempfile.TemporaryDirectory() as d:
            report = os.path.join(d, "ks.json")
            cmd = [exe, "scan", path, "--format", "json", "--output", report, "--logger", "error", "--keep-local"]
            art = os.environ.get("KUBESCAPE_ARTIFACTS")
            if art:
                # Frozen rules (from `kubescape download artifacts`), so results do not change
                # between runs. AllControls gives the same findings as the default online scan
                # (WorkloadScan is a subset of it and fails to load offline).
                cmd = [exe, "scan", "framework", "allcontrols", path, "--format", "json", "--output", report,
                       "--logger", "error", "--keep-local", "--use-artifacts-from", os.path.expanduser(art)]
            _run(cmd)
            if os.path.exists(report) and os.path.getsize(report) > 0:
                data = json.load(open(report))
                break
    if data is None:
        raise RuntimeError("kubescape produced no report")
    summary = (data.get("summaryDetails") or {}).get("controls", {})
    findings = []
    for res in data.get("results") or []:
        for c in res.get("controls", []):
            if (c.get("status") or {}).get("status") != "failed":
                continue
            cid, name = c["controlID"], c.get("name", "")
            sev = (summary.get(cid) or {}).get("scoreFactor")
            findings.append(dict(scanner="kubescape", rule_id=cid, title=name, severity=sev,
                                 category=categorize("kubescape", cid, name)))
    return findings


def run_trivy(path):
    out = _run(["trivy", "config", "--format", "json", "--quiet", path])
    data = json.loads(out.stdout or "{}")
    findings = []
    for r in data.get("Results") or []:
        for m in r.get("Misconfigurations") or []:
            if m.get("Status") != "FAIL":
                continue
            rid = m.get("ID", "")
            findings.append(dict(scanner="trivy", rule_id=rid, title=m.get("Title", ""),
                                 severity=m.get("Severity"), category=categorize("trivy", rid, m.get("Title", ""))))
    return findings


def run_kics(path):
    """KICS built from source needs its query and library folders. Set
    KICS_HOME to the cloned kics folder (e.g. ~/research/LLM_SecConFig_submission/kics);
    the binary is then KICS_HOME/bin/kics, queries KICS_HOME/assets/queries."""
    home = os.environ.get("KICS_HOME")
    exe = os.path.join(home, "bin", "kics") if home else shutil.which("kics")
    cmd = [exe, "scan", "-p", path, "--report-formats", "json", "--no-progress", "--silent"]
    if home:
        cmd += ["-q", os.path.join(home, "assets", "queries"), "-b", os.path.join(home, "assets", "libraries")]
    with tempfile.TemporaryDirectory() as d:
        _run(cmd + ["-o", d, "--output-name", "results"])
        report = os.path.join(d, "results.json")
        if not os.path.exists(report):
            raise RuntimeError("kics produced no report")
        data = json.load(open(report))
    return [dict(scanner="kics", rule_id=q.get("query_id", ""), title=q.get("query_name", ""),
                 severity=q.get("severity"), category=categorize("kics", q.get("query_id", ""), q.get("query_name", "")))
            for q in data.get("queries") or []]


RUNNERS = {"checkov": run_checkov, "kubescape": run_kubescape, "trivy": run_trivy, "kics": run_kics}


def available(wanted=None):
    """Scanners to use. Set SCANNERS=checkov,kics,kubescape to fix the set explicitly
    (recommended, so every run uses the same scanners)."""
    if wanted is None:
        env = os.environ.get("SCANNERS")
        wanted = env.split(",") if env else ("checkov", "kubescape", "trivy", "kics")
    found = []
    for s in wanted:
        if s == "kics" and os.environ.get("KICS_HOME"):
            if os.path.exists(os.path.join(os.environ["KICS_HOME"], "bin", "kics")):
                found.append(s)
        elif shutil.which(s):
            found.append(s)
    return found


def scan_all(path, scanners):
    """Return ({scanner: [findings]}, {scanner: error message})."""
    results, errors = {}, {}
    for s in scanners:
        try:
            results[s] = RUNNERS[s](path)
        except Exception as e:  # keep going; a broken scanner must not stop the study
            errors[s] = f"{type(e).__name__}: {e}"
    return results, errors


def votes_by_category(results):
    """{category: set(scanners that flag it)} over scanners that ran successfully."""
    votes = {}
    for scanner, findings in results.items():
        for f in findings:
            votes.setdefault(f["category"], set()).add(scanner)
    return votes


def is_majority(n_votes, n_scanners):
    return n_scanners > 0 and n_votes > n_scanners / 2

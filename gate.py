"""Evidence-based pre-remediation gate (version 1, rule-based).

For every failed Checkov check on a resource, the gate looks only at evidence
available BEFORE any repair and labels the finding AUTO or DEFER:

  R1 cross-resource  - the fix needs another Kubernetes object (e.g. NetworkPolicy)
  R2 risky change    - the usual fix changes namespace, image or credentials
  R3 low agreement   - the finding is not confirmed by a majority of scanners
  R4 incomplete ctx  - the fix touches references (Secrets, ServiceAccount) whose
                       use cannot be checked from the configuration we have

Only AUTO findings are passed to LLMSecConfig. Each decision keeps its reasons so
it can be explained and audited later.

Usage (stand-alone, no LLM needed):
    python gate.py <resource.yaml> [--chart <rendered chart file>] [--out gate_decision.json]
"""
import argparse
import json

import yaml

from categories import CROSS_RESOURCE, RISKY
from scanners import available, is_majority, scan_all, votes_by_category

WORKLOAD_KINDS = {"Deployment", "StatefulSet", "DaemonSet", "ReplicaSet", "Job", "CronJob", "Pod"}


def pod_spec(doc):
    spec = (doc or {}).get("spec") or {}
    if doc.get("kind") == "CronJob":
        spec = ((spec.get("jobTemplate") or {}).get("spec") or {})
    return (spec.get("template") or {}).get("spec") or spec if doc.get("kind") != "Pod" else spec


def references(doc):
    """Names of Secrets, ConfigMaps, PVCs and the ServiceAccount a workload refers to."""
    ps = pod_spec(doc) if doc.get("kind") in WORKLOAD_KINDS else {}
    refs = {"Secret": set(), "ConfigMap": set(), "PersistentVolumeClaim": set(), "ServiceAccount": set()}
    if ps.get("serviceAccountName"):
        refs["ServiceAccount"].add(ps["serviceAccountName"])
    for v in ps.get("volumes") or []:
        if "secret" in v: refs["Secret"].add(v["secret"].get("secretName"))
        if "configMap" in v: refs["ConfigMap"].add(v["configMap"].get("name"))
        if "persistentVolumeClaim" in v: refs["PersistentVolumeClaim"].add(v["persistentVolumeClaim"].get("claimName"))
    for c in (ps.get("containers") or []) + (ps.get("initContainers") or []):
        for e in c.get("env") or []:
            vf = e.get("valueFrom") or {}
            if "secretKeyRef" in vf: refs["Secret"].add(vf["secretKeyRef"].get("name"))
            if "configMapKeyRef" in vf: refs["ConfigMap"].add(vf["configMapKeyRef"].get("name"))
        for ef in c.get("envFrom") or []:
            if "secretRef" in ef: refs["Secret"].add(ef["secretRef"].get("name"))
            if "configMapRef" in ef: refs["ConfigMap"].add(ef["configMapRef"].get("name"))
    return {k: {x for x in v if x} for k, v in refs.items()}


def sa_has_rbac(doc, chart_docs):
    """True if the workload's ServiceAccount is bound to a Role/ClusterRole in the chart,
    i.e. the workload probably calls the Kubernetes API and needs its token."""
    sa = pod_spec(doc).get("serviceAccountName") if doc.get("kind") in WORKLOAD_KINDS else None
    if not sa:
        return False
    for d in chart_docs:
        if (d or {}).get("kind") in ("RoleBinding", "ClusterRoleBinding"):
            for s in d.get("subjects") or []:
                if s.get("kind") == "ServiceAccount" and s.get("name") == sa:
                    return True
    return False


def decide(resource, chart_docs, scan_results):
    """Return the gate decision for one resource given all scanners' findings on it."""
    n = len(scan_results)
    votes = votes_by_category(scan_results)
    rbac = sa_has_rbac(resource, chart_docs)
    findings = []
    for f in scan_results.get("checkov", []):
        cat, voters = f["category"], sorted(votes.get(f["category"], {"checkov"}))
        reasons = []
        if cat in CROSS_RESOURCE or f["rule_id"].startswith("CKV2_"):
            reasons.append("R1 cross-resource: fix needs another Kubernetes object")
        if cat in RISKY:
            reasons.append("R2 risky change: fix alters namespace, image or credentials")
        if not is_majority(len(voters), n):
            reasons.append(f"R3 low agreement: {len(voters)}/{n} scanners")
        if cat == "sa_token" and rbac:
            reasons.append("R4 incomplete context: ServiceAccount has RBAC bindings, token likely needed")
        findings.append(dict(check_id=f["rule_id"], title=f["title"], category=cat,
                             votes=len(voters), scanners_run=n, voters=voters,
                             decision="DEFER" if reasons else "AUTO", reasons=reasons))
    auto = [x["check_id"] for x in findings if x["decision"] == "AUTO"]
    return dict(scanners_run=sorted(scan_results), n_findings=len(findings), n_auto=len(auto),
                n_defer=len(findings) - len(auto), auto_check_ids=auto,
                resource_decision="AUTO" if auto else "DEFER", sa_has_rbac=rbac,
                references={k: sorted(v) for k, v in references(resource).items()}, findings=findings)


def gate_file(resource_path, chart_path=None, scanners=None):
    resource = yaml.safe_load(open(resource_path))
    chart_docs = [d for d in yaml.safe_load_all(open(chart_path))] if chart_path else [resource]
    scanners = scanners or available()
    results, errors = scan_all(resource_path, scanners)
    out = decide(resource, chart_docs, results)
    out["scanner_errors"] = errors
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("resource")
    ap.add_argument("--chart", help="full rendered chart file the resource came from")
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    res = gate_file(a.resource, a.chart)
    txt = json.dumps(res, indent=2)
    if a.out:
        open(a.out, "w").write(txt)
    print(txt)

"""Pre-repair gate (gate.py decide()): which findings go to the LLM (AUTO) and which are DEFERred.

Findings are given directly, so no scanner is run. Each finding needs a category; the
scanners' votes are counted per category, exactly as in a real run."""
import pytest

gate = pytest.importorskip("gate")
from categories import CROSS_RESOURCE, RISKY
from scanners import is_majority
from k8s_fixtures import RBAC_FOR_WEB_SA, deployment

SAFE = "zz_test_safe_category"            # a category that is neither cross-resource nor risky
assert SAFE not in CROSS_RESOURCE and SAFE not in RISKY


def f(cat, rule="CKV_K8S_1"):
    return {"rule_id": rule, "title": "t", "category": cat}


def decide(scan, chart=None):
    o = deployment()
    return gate.decide(o, chart or [o], scan)


def only(d):
    assert d["n_findings"] == 1
    return d["findings"][0]


def test_majority_rule():
    assert is_majority(2, 3) and is_majority(3, 3)
    assert not is_majority(1, 3)
    assert is_majority(1, 1), "UC2 (Checkov only) needs 1/1 to count as a majority"


def test_confirmed_safe_finding_is_auto():
    d = decide({"checkov": [f(SAFE)], "kics": [f(SAFE)], "kubescape": []})
    x = only(d)
    assert x["decision"] == "AUTO" and x["reasons"] == []
    assert d["resource_decision"] == "AUTO" and d["auto_check_ids"] == ["CKV_K8S_1"]


def test_finding_seen_by_checkov_only_is_deferred_R3():
    x = only(decide({"checkov": [f(SAFE)], "kics": [], "kubescape": []}))
    assert x["decision"] == "DEFER" and any(r.startswith("R3") for r in x["reasons"])


def test_checkov_only_condition_single_scanner_is_auto():
    assert only(decide({"checkov": [f(SAFE)]}))["decision"] == "AUTO"


def test_ckv2_rules_are_cross_resource_R1():
    x = only(decide({"checkov": [f(SAFE, "CKV2_K8S_6")], "kics": [f(SAFE)], "kubescape": [f(SAFE)]}))
    assert any(r.startswith("R1") for r in x["reasons"])


@pytest.mark.skipif(not CROSS_RESOURCE, reason="no cross-resource categories defined")
def test_cross_resource_category_R1():
    c = sorted(CROSS_RESOURCE)[0]
    x = only(decide({"checkov": [f(c)], "kics": [f(c)], "kubescape": [f(c)]}))
    assert any(r.startswith("R1") for r in x["reasons"])


@pytest.mark.skipif(not RISKY, reason="no risky categories defined")
def test_risky_category_R2():
    c = sorted(RISKY)[0]
    x = only(decide({"checkov": [f(c)], "kics": [f(c)], "kubescape": [f(c)]}))
    assert any(r.startswith("R2") for r in x["reasons"])


def test_sa_token_deferred_only_when_rbac_bound_R4():
    scan = {"checkov": [f("sa_token")], "kics": [f("sa_token")], "kubescape": [f("sa_token")]}
    with_rbac = only(decide(scan, [deployment()] + RBAC_FOR_WEB_SA))
    assert any(r.startswith("R4") for r in with_rbac["reasons"])
    without = only(decide(scan))
    assert not any(r.startswith("R4") for r in without["reasons"])


def test_every_defer_has_a_reason_and_every_auto_has_none():
    scan = {"checkov": [f(SAFE), f(SAFE, "CKV2_K8S_1"), f("other_cat", "CKV_K8S_9")],
            "kics": [f(SAFE)], "kubescape": []}
    d = decide(scan)
    for x in d["findings"]:
        assert (x["decision"] == "DEFER") == bool(x["reasons"])
    assert d["n_auto"] + d["n_defer"] == d["n_findings"] == 3


def test_no_findings_means_nothing_to_send():
    d = decide({"checkov": [], "kics": [], "kubescape": []})
    assert d["n_findings"] == 0 and d["resource_decision"] == "DEFER"


def test_references_are_listed_for_the_audit_trail():
    o = deployment()
    o["spec"]["template"]["spec"]["volumes"].append({"name": "s", "secret": {"secretName": "db"}})
    o["spec"]["template"]["spec"]["containers"][0]["envFrom"] = [{"configMapRef": {"name": "cfg"}}]
    r = gate.references(o)
    assert r["Secret"] == {"db"} and r["ConfigMap"] == {"cfg"} and r["ServiceAccount"] == {"web-sa"}

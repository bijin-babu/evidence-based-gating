"""Gate v2 preservation check (preserve.py): what is allowed to change, what blocks."""
import pytest

from preserve import (diff_paths, disallowed_changes, image_change, preservation_violations,
                      sa_has_rbac, size_change_pct)
from k8s_fixtures import RBAC_FOR_WEB_SA, SECURE_CTX, clone, container, deployment, pod_of


def reasons(orig, gen, level="standard", chart=None):
    return preservation_violations(orig, gen, chart or [orig], None, level)


# ---------- diff_paths ----------
def test_identical_documents_have_no_differences():
    assert diff_paths(deployment(), deployment()) == []


def test_diff_reports_added_removed_and_changed_values():
    a = {"x": 1, "y": [1, 2], "z": {"k": "v"}}
    b = {"x": 2, "y": [1], "w": True, "z": {"k": "v"}}
    assert set(diff_paths(a, b)) == {"$.x", "$.y.length", "$.w"}


def test_bool_versus_int_counts_as_a_change():
    assert diff_paths({"a": True}, {"a": 1}) == ["$.a"]


# ---------- security-only repairs pass ----------
def test_adding_container_security_context_and_resources_is_allowed():
    o = deployment(); g = clone(o)
    container(g)["securityContext"] = SECURE_CTX
    container(g)["resources"] = {"limits": {"cpu": "500m", "memory": "128Mi"}}
    container(g)["livenessProbe"] = {"httpGet": {"path": "/", "port": 80}}
    container(g)["imagePullPolicy"] = "Always"
    pod_of(g)["securityContext"] = {"runAsNonRoot": True}
    for level in ("strict", "standard", "lenient"):
        assert reasons(o, g, level) == []


def test_seccomp_annotation_is_allowed():
    o = deployment(); g = clone(o)
    g["spec"]["template"]["metadata"]["annotations"] = {
        "seccomp.security.alpha.kubernetes.io/pod": "runtime/default"}
    assert reasons(o, g) == []


# ---------- application changes block ----------
@pytest.mark.parametrize("change, expected", [
    (lambda g: container(g).__setitem__("command", ["sh"]), "command/args"),
    (lambda g: container(g).__setitem__("args", []), "command/args"),
    (lambda g: container(g).__setitem__("env", []), "environment"),
    (lambda g: container(g).__setitem__("ports", [{"containerPort": 8080}]), "ports"),
    (lambda g: container(g).__setitem__("volumeMounts", []), "volume mounts"),
    (lambda g: pod_of(g).__setitem__("volumes", []), "volumes"),
    (lambda g: container(g).__setitem__("name", "renamed"), "container renamed"),
    (lambda g: pod_of(g)["containers"].append({"name": "x", "image": "busybox"}), "containers added"),
    (lambda g: g["spec"]["selector"]["matchLabels"].__setitem__("app", "other"), "selector"),
    (lambda g: container(g).__setitem__("image", "busybox:1.36"), "image"),
    (lambda g: g["metadata"].__setitem__("name", "web2"), "renamed"),
])
def test_application_changes_are_blocked(change, expected):
    o = deployment(); g = clone(o); change(g)
    r = reasons(o, g)
    assert r, "change should have been blocked"
    assert any(expected in x for x in r), r


def test_hello_world_replacement_is_blocked():
    o = deployment(); g = clone(o)
    pod_of(g)["containers"] = [{"name": "hello", "image": "busybox:1.36",
                                "command": ["echo", "Hello World"], "securityContext": SECURE_CTX}]
    pod_of(g).pop("volumes")
    r = reasons(o, g)
    assert any("P1" in x for x in r)


# ---------- strictness levels ----------
def test_adding_a_namespace_blocks_only_at_strict():
    o = deployment(); g = clone(o); g["metadata"]["namespace"] = "prod"
    assert reasons(o, g, "strict")
    assert reasons(o, g, "standard") == []


def test_changing_an_existing_namespace_always_blocks():
    o = deployment(); o["metadata"]["namespace"] = "a"
    g = clone(o); g["metadata"]["namespace"] = "b"
    assert reasons(o, g, "lenient")


def test_image_tag_change_allowed_at_standard_not_strict():
    o = deployment(); g = clone(o); container(g)["image"] = "nginx:1.27"
    assert reasons(o, g, "strict")
    assert reasons(o, g, "standard") == []


def test_valid_digest_only_allowed_at_lenient():
    o = deployment(); g = clone(o)
    container(g)["image"] = "nginx:1.25@sha256:" + "a" * 64
    assert reasons(o, g, "standard")
    assert reasons(o, g, "lenient") == []


def test_invented_short_digest_blocks_at_every_level():
    o = deployment(); g = clone(o); container(g)["image"] = "nginx@sha256:1234abcd"
    for level in ("strict", "standard", "lenient"):
        assert reasons(o, g, level)


# ---------- image_change ----------
@pytest.mark.parametrize("a, b, kind", [
    ("nginx:1.25", "nginx:1.27", "tag"),
    ("nginx", "docker.io/library/nginx:1.27", "tag"),
    ("nginx:1.25", "nginx@sha256:" + "f" * 64, "digest"),
    ("nginx:1.25", "nginx@sha256:abc", "bad_digest"),
    ("nginx:1.25", "busybox:1.25", "repo"),
    ("registry.local:5000/team/app:1", "registry.local:5000/team/app:2", "tag"),
    ("quay.io/a/app:1", "docker.io/a/app:1", "repo"),
])
def test_image_change_classification(a, b, kind):
    assert image_change(a, b) == kind


# ---------- P2 token with RBAC ----------
def test_token_off_blocked_when_service_account_has_rbac():
    o = deployment(); g = clone(o); pod_of(g)["automountServiceAccountToken"] = False
    assert any("P2" in x for x in reasons(o, g, chart=[o] + RBAC_FOR_WEB_SA))


def test_token_off_allowed_without_rbac():
    o = deployment(); g = clone(o); pod_of(g)["automountServiceAccountToken"] = False
    assert reasons(o, g) == []


def test_sa_has_rbac_ignores_other_service_accounts():
    other = [{"kind": "ClusterRoleBinding", "subjects": [{"kind": "ServiceAccount", "name": "other"}]}]
    assert sa_has_rbac(deployment(), RBAC_FOR_WEB_SA) is True
    assert sa_has_rbac(deployment(), other) is False
    assert sa_has_rbac(deployment(), [{"kind": "RoleBinding", "subjects": None}]) is False


# ---------- P4 size ----------
def test_size_change_percentage():
    o = deployment()
    assert size_change_pct(o, o) == 0.0
    g = clone(o); pod_of(g).pop("volumes"); container(g).pop("env"); container(g).pop("volumeMounts")
    assert size_change_pct(o, g) < 0


# ---------- known limits, recorded so the report can state them ----------
def test_LIMIT_rbac_rule_resources_count_as_a_security_setting():
    """'resources' is on the allow-list for container limits, but the same key name is used in
    RBAC Role rules. A change to which API resources a Role may touch is therefore NOT blocked
    by P1. This test documents the behaviour (it passes while the limit exists)."""
    o = {"apiVersion": "rbac.authorization.k8s.io/v1", "kind": "Role", "metadata": {"name": "r"},
         "rules": [{"apiGroups": [""], "resources": ["pods"], "verbs": ["get"]}]}
    g = clone(o); g["rules"][0]["resources"] = ["secrets"]
    assert disallowed_changes(o, g, "strict") == []


def test_LIMIT_turning_host_network_on_is_not_blocked_by_p1():
    """hostNetwork is on the allow-list in both directions; only the security-only patch
    (secpatch.py) restricts it to switching OFF. Scanners still flag hostNetwork: true."""
    o = deployment(); g = clone(o); pod_of(g)["hostNetwork"] = True
    assert disallowed_changes(o, g, "strict") == []

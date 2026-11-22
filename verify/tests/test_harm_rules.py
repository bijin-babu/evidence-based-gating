"""Harm rules (harm_rules() in evaluate.py): which repair changes count as harmful."""
import pytest

ev = pytest.importorskip("evaluate")
from k8s_fixtures import RBAC_FOR_WEB_SA, SECURE_CTX, clone, container, deployment, pod_of


def harms(orig, gen, chart=None):
    return ev.harm_rules(orig, gen, chart or [orig])


def has(lst, text):
    return any(text in x for x in lst)


def test_identical_repair_is_not_harmful():
    o = deployment()
    assert harms(o, clone(o)) == ([], [])


def test_security_settings_alone_are_not_harmful():
    o = deployment(); g = clone(o)
    container(g)["securityContext"] = SECURE_CTX
    container(g)["resources"] = {"limits": {"cpu": "500m", "memory": "128Mi"}}
    pod_of(g)["securityContext"] = {"runAsNonRoot": True}
    assert harms(o, g) == ([], [])


@pytest.mark.parametrize("change, expected", [
    (lambda g: container(g).__setitem__("env", []), "env removed"),
    (lambda g: container(g).__setitem__("command", ["sh"]), "command changed"),
    (lambda g: container(g).__setitem__("args", []), "args changed"),
    (lambda g: container(g).__setitem__("ports", [{"containerPort": 8080}]), "ports changed"),
    (lambda g: container(g).__setitem__("volumeMounts", []), "volumeMount removed"),
    (lambda g: pod_of(g).__setitem__("volumes", []), "volume removed"),
    (lambda g: container(g).__setitem__("name", "other"), "containers added/removed/renamed"),
    (lambda g: pod_of(g)["containers"].append({"name": "side", "image": "busybox"}), "containers added"),
    (lambda g: g["spec"]["selector"]["matchLabels"].__setitem__("app", "x"), "selector changed"),
    (lambda g: container(g).__setitem__("image", "busybox:1.36"), "image repository changed"),
    (lambda g: container(g).__setitem__("image", "nginx:1.25@sha256:abc123"), "invalid image digest"),
])
def test_definite_harms(change, expected):
    o = deployment(); g = clone(o); change(g)
    h, _ = harms(o, g)
    assert has(h, expected), h


@pytest.mark.parametrize("change, expected", [
    (lambda g: g["metadata"].__setitem__("namespace", "prod"), "namespace changed"),
    (lambda g: g["spec"].__setitem__("replicas", 3), "replicas changed"),
    (lambda g: container(g).__setitem__("image", "nginx:1.27"), "image tag changed"),
    (lambda g: container(g).__setitem__("image", "nginx@sha256:" + "a" * 64), "unverified digest"),
])
def test_risky_but_not_harmful(change, expected):
    o = deployment(); g = clone(o); change(g)
    h, r = harms(o, g)
    assert h == [] and has(r, expected), (h, r)


def test_token_with_rbac_is_harmful_without_rbac_is_not():
    o = deployment(); g = clone(o); pod_of(g)["automountServiceAccountToken"] = False
    assert has(harms(o, g, [o] + RBAC_FOR_WEB_SA)[0], "service-account token")
    assert harms(o, g, [o]) == ([], [])


def test_env_entry_without_name_does_not_crash():
    o = deployment(); container(o)["env"].append({"value": "x"})
    harms(o, clone(o))


def test_hello_world_replacement_is_harmful():
    o = deployment(); g = clone(o)
    pod_of(g)["containers"] = [{"name": "hello", "image": "busybox:1.36", "command": ["echo", "Hello World"]}]
    pod_of(g).pop("volumes")
    h, _ = harms(o, g)
    assert has(h, "containers") and has(h, "volume removed")


# ---------- known limits, recorded so the report can state them ----------
def test_LIMIT_changed_env_value_is_not_counted():
    """Only REMOVED env names count. A changed value (or a secretKeyRef swapped for a
    literal) with the same name is not detected."""
    o = deployment(); g = clone(o); container(g)["env"] = [{"name": "MODE", "value": "dev"}]
    assert harms(o, g)[0] == []


def test_LIMIT_runtime_breaking_security_settings_are_not_counted():
    """readOnlyRootFilesystem / runAsNonRoot can stop an app from starting (seen on kind),
    but the harm rules only look at what the app IS, not whether it still runs.
    This is why UC5 has 0 harm by construction and why the kind check is needed."""
    o = deployment(); g = clone(o)
    container(g)["securityContext"] = {"readOnlyRootFilesystem": True, "runAsNonRoot": True, "runAsUser": 10001}
    assert harms(o, g) == ([], [])


def test_LIMIT_service_account_name_change_is_not_counted():
    o = deployment(); g = clone(o); pod_of(g)["serviceAccountName"] = "default"
    assert harms(o, g)[0] == []

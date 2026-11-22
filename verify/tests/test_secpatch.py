"""UC5 security-only patch (secpatch.py): only security settings are copied, nothing else."""
from preserve import diff_paths
from secpatch import build_patch, template_meta
from k8s_fixtures import RBAC_FOR_WEB_SA, SECURE_CTX, clone, container, deployment, pod_of

APP_FIELDS = ("image", "command", "args", "env", "ports", "volumeMounts", "name")


def assert_app_unchanged(orig, patched):
    for i, c in enumerate(pod_of(orig)["containers"]):
        for k in APP_FIELDS:
            assert container(patched, i).get(k) == c.get(k), k
    assert pod_of(patched).get("volumes") == pod_of(orig).get("volumes")
    assert patched["spec"]["selector"] == orig["spec"]["selector"]
    assert patched["metadata"] == orig["metadata"]


def test_security_settings_are_copied():
    o = deployment(); g = clone(o)
    container(g)["securityContext"] = SECURE_CTX
    container(g)["resources"] = {"limits": {"memory": "128Mi"}}
    pod_of(g)["securityContext"] = {"runAsNonRoot": True}
    p, applied, _ = build_patch(o, g, [o])
    assert container(p)["securityContext"] == SECURE_CTX
    assert container(p)["resources"] == {"limits": {"memory": "128Mi"}}
    assert pod_of(p)["securityContext"] == {"runAsNonRoot": True}
    assert len(applied) == 3


def test_everything_else_in_the_proposal_is_ignored():
    o = deployment(); g = clone(o)
    container(g)["securityContext"] = SECURE_CTX
    container(g)["image"] = "nginx@sha256:1234"           # invented digest
    container(g)["command"] = ["sh"]; container(g)["env"] = []
    pod_of(g)["volumes"] = []; g["metadata"]["namespace"] = "prod"
    g["spec"]["replicas"] = 3
    p, applied, skipped = build_patch(o, g, [o])
    assert_app_unchanged(o, p)
    assert p["spec"]["replicas"] == 1
    assert applied == ["container app: securityContext"]
    assert any("image" in s for s in skipped) and any("namespace" in s for s in skipped)


def test_patch_only_ever_touches_allowed_paths():
    o = deployment(); g = clone(o)
    container(g)["securityContext"] = SECURE_CTX; container(g)["image"] = "x:1"
    g["spec"]["template"]["metadata"]["annotations"] = {
        "container.apparmor.security.beta.kubernetes.io/app": "runtime/default", "team": "x"}
    p, _, _ = build_patch(o, g, [o])
    for path in diff_paths(o, p):
        assert ("securityContext" in path or "annotations" in path), path
    assert "team" not in p["spec"]["template"]["metadata"]["annotations"]


def test_renamed_container_gets_no_patch():
    o = deployment(); g = clone(o)
    container(g)["name"] = "app-v2"; container(g)["securityContext"] = SECURE_CTX
    p, applied, _ = build_patch(o, g, [o])
    assert p == o and applied == []


def test_token_not_disabled_when_service_account_has_rbac():
    o = deployment(); g = clone(o); pod_of(g)["automountServiceAccountToken"] = False
    p, applied, _ = build_patch(o, g, [o] + RBAC_FOR_WEB_SA)
    assert "automountServiceAccountToken" not in pod_of(p) and applied == []
    p, applied, _ = build_patch(o, g, [o])
    assert pod_of(p)["automountServiceAccountToken"] is False


def test_host_namespaces_only_switched_off():
    o = deployment(hostNetwork=True, hostPID=False); g = clone(o)
    pod_of(g)["hostNetwork"] = False; pod_of(g)["hostPID"] = True
    p, _, _ = build_patch(o, g, [o])
    assert pod_of(p)["hostNetwork"] is False
    assert pod_of(p)["hostPID"] is False                   # never switched ON


def test_service_account_document():
    o = {"apiVersion": "v1", "kind": "ServiceAccount", "metadata": {"name": "web-sa"}}
    g = clone(o); g["automountServiceAccountToken"] = False
    assert build_patch(o, g, [o])[0]["automountServiceAccountToken"] is False
    assert "automountServiceAccountToken" not in build_patch(o, g, [o] + RBAC_FOR_WEB_SA)[0]


def test_null_annotations_and_null_template_metadata_do_not_crash():
    o = deployment(); o["spec"]["template"]["metadata"] = None
    g = deployment(); g["spec"]["template"]["metadata"] = {
        "annotations": {"seccomp.security.alpha.kubernetes.io/pod": "runtime/default"}}
    p, applied, _ = build_patch(o, g, [o])
    assert applied == ["annotation seccomp.security.alpha.kubernetes.io/pod"]
    o2 = deployment(); o2["spec"]["template"]["metadata"]["annotations"] = None
    build_patch(o2, g, [o2])                                 # must not raise


def test_invalid_or_different_kind_proposal_is_deferred():
    o = deployment()
    for g in (None, "not yaml", {"kind": "Service"}):
        p, applied, skipped = build_patch(o, g, [o])
        assert p == o and applied == [] and skipped


def test_cronjob_and_pod_kinds():
    cj = {"kind": "CronJob", "metadata": {"name": "c"}, "spec": {"jobTemplate": {"spec": {"template": {
        "spec": {"containers": [{"name": "a", "image": "x:1"}]}}}}}}
    g = clone(cj)
    g["spec"]["jobTemplate"]["spec"]["template"]["spec"]["containers"][0]["securityContext"] = SECURE_CTX
    assert build_patch(cj, g, [cj])[1] == ["container a: securityContext"]
    pod = {"kind": "Pod", "metadata": {"name": "p"}, "spec": {"containers": [{"name": "a", "image": "x:1"}]}}
    g = clone(pod); g["spec"]["containers"][0]["resources"] = {"limits": {"cpu": "1"}}
    assert build_patch(pod, g, [pod])[1] == ["container a: resources"]


def test_original_is_never_modified_in_place():
    o = deployment(); before = clone(o); g = clone(o)
    container(g)["securityContext"] = SECURE_CTX
    build_patch(o, g, [o])
    assert o == before


def test_template_meta_without_template():
    assert template_meta({"kind": "Deployment", "spec": {}}) == {}


def test_LIMIT_security_context_is_replaced_as_a_whole():
    """The patch copies the proposal's securityContext block as it is. If the LLM leaves out a
    field the original had (here fsGroup, which gives the pod write access to its volume), that
    field is lost. This is one plausible cause of the kind crash-loops seen for UC5, next to
    readOnlyRootFilesystem: true. The test documents the behaviour (it passes while it exists)."""
    o = deployment(securityContext={"runAsUser": 1000, "fsGroup": 2000})
    g = clone(o); pod_of(g)["securityContext"] = {"runAsNonRoot": True}
    p, _, _ = build_patch(o, g, [o])
    assert "fsGroup" not in pod_of(p)["securityContext"]


def test_missing_or_null_template_metadata_is_left_alone():
    """Found by verify_results.py: the patch used to turn a missing/null pod-template metadata
    into an empty {} even when no annotation was added (cases 004, 060, 104, 132, 144)."""
    for meta in (None, "missing"):
        o = deployment()
        if meta == "missing":
            o["spec"]["template"].pop("metadata")
        else:
            o["spec"]["template"]["metadata"] = None
        g = clone(o); container(g)["securityContext"] = SECURE_CTX
        p, _, _ = build_patch(o, g, [o])
        assert diff_paths(o, p) == ["$.spec.template.spec.containers[0].securityContext"]

"""Preservation check for gate v2: did the repair keep the application intact?

The scanners only report what IS in a YAML, not what is MISSING. A repair that deletes
most of a workload (in the extreme, replaces it with a "Hello World" container) gets
FEWER findings and passes gate v1 ("converged, changed, no scanner worse").

Gate v2 adds evidence of a different kind: a repair may only change SECURITY SETTINGS.
Everything that defines what the application is and does must stay as it was.

    preservation_violations(original, repaired, chart_docs, repaired_path) -> list of reasons
    (empty list = the repair preserved the application)

Rules
    P1  only security settings may change (securityContext, resources, probes,
        imagePullPolicy, host namespaces, automountServiceAccountToken, annotations).
        Anything else that changes - image, command, args, env, ports, volumes,
        containers, selector, labels, name, namespace, rules ... - is reported.
    P2  the service-account token must not be disabled when the chart binds that
        ServiceAccount to a Role/ClusterRole (the app then needs the token).
    P3  the repaired YAML must be valid Kubernetes (kubeconform -strict).
    P4  the YAML must not shrink by 20% or more.
This is an allow-list, written as a general principle, not a list of known harms.

Strictness levels (scanner rules themselves ask for namespace and image changes, so a
pure allow-list rejects almost every repair; the levels make that trade-off explicit):
    strict    everything outside security settings blocks (incl. namespace and image)
    standard  also allowed: adding a namespace where the original had none, changing the
              image TAG of the same repository, adding top-level metadata labels.
              Still blocked: image digests (cannot be verified offline - an invented
              digest breaks the pull), other image/repository changes, everything else.
    lenient   standard + image digests that look valid (64 hex characters)
"""
LEVELS = ("strict", "standard", "lenient")
import re
import shutil
import subprocess

import yaml

WORKLOAD_KINDS = {"Deployment", "StatefulSet", "DaemonSet", "ReplicaSet", "Job", "CronJob", "Pod"}

# a changed path is allowed if it passes through one of these keys
ALLOWED_KEYS = ("securityContext", "resources", "livenessProbe", "readinessProbe", "startupProbe",
                "imagePullPolicy", "hostNetwork", "hostPID", "hostIPC", "automountServiceAccountToken",
                "annotations")
_ALLOWED = re.compile(r"(^|\.)(" + "|".join(ALLOWED_KEYS) + r")(\.|\[|$)")

# friendly names for the most common disallowed changes (first match wins)
FRIENDLY = [
    (r"\.image$", "container image changed"),
    (r"\.(command|args)(\.|\[|$)", "container command/args changed"),
    (r"\.(env|envFrom)(\.|\[|$)", "environment variables changed/removed"),
    (r"\.ports(\.|\[|$)", "ports changed"),
    (r"\.volumeMounts(\.|\[|$)", "volume mounts changed/removed"),
    (r"\.volumes(\.|\[|$)", "volumes changed/removed"),
    (r"\.(containers|initContainers)(\.length|$)", "containers added/removed"),
    (r"\.(containers|initContainers)\[\d+\]\.name$", "container renamed"),
    (r"^\$\.spec\.selector(\.|$)", "selector changed"),
    (r"\.labels(\.|$)", "labels changed"),
    (r"^\$\.metadata\.namespace$", "namespace changed"),
    (r"^\$\.metadata\.name$", "resource renamed"),
    (r"^\$\.kind$", "kind changed"),
    (r"\.serviceAccountName$", "serviceAccountName changed"),
]


def diff_paths(a, b, path="$"):
    """All paths where a and b differ (added, removed or changed values)."""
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


def pod_spec(doc):
    spec = (doc or {}).get("spec") or {}
    if doc.get("kind") == "Pod":
        return spec
    if doc.get("kind") == "CronJob":
        spec = (spec.get("jobTemplate") or {}).get("spec") or {}
    return (spec.get("template") or {}).get("spec") or {}


def sa_has_rbac(doc, chart_docs):
    sa = pod_spec(doc).get("serviceAccountName") if (doc or {}).get("kind") in WORKLOAD_KINDS else None
    if not sa:
        return False
    for d in chart_docs or []:
        if (d or {}).get("kind") in ("RoleBinding", "ClusterRoleBinding"):
            for s in d.get("subjects") or []:
                if (s or {}).get("kind") == "ServiceAccount" and s.get("name") == sa:
                    return True
    return False


_KC = {}


def kubeconform_ok(path):
    if path in _KC:
        return _KC[path]
    _KC[path] = _kubeconform(path)
    return _KC[path]


def _kubeconform(path):
    exe = shutil.which("kubeconform")
    if not exe or not path:
        return None
    r = subprocess.run([exe, "-strict", "-ignore-missing-schemas", "-summary", path], capture_output=True, text=True)
    return r.returncode == 0


def size_change_pct(orig, gen):
    a = len(yaml.safe_dump(orig, sort_keys=True).splitlines())
    b = len(yaml.safe_dump(gen, sort_keys=True).splitlines())
    return round(100 * (b - a) / a, 1) if a else 0.0


_TOKEN = re.compile(r"\.([^.\[]+)|\[(\d+)\]")


def get_path(doc, path):
    cur = doc
    for key, idx in _TOKEN.findall(path[1:]):
        try:
            cur = cur[int(idx)] if idx else cur.get(key)
        except (KeyError, IndexError, TypeError, AttributeError):
            return None
        if cur is None:
            return None
    return cur


def image_change(a, b):
    """'repo' (different image), 'tag', 'digest' (64 hex), 'bad_digest' or 'other'."""
    a, b = a or "", b or ""
    def repo(ref):
        ref = ref.split("@")[0]
        for pre in ("docker.io/", "index.docker.io/"):
            ref = ref[len(pre):] if ref.startswith(pre) else ref
        ref = ref[len("library/"):] if ref.startswith("library/") else ref
        last = ref.rsplit("/", 1)[-1]
        return ref[: len(ref) - len(last)] + last.split(":")[0]
    if repo(a) != repo(b):
        return "repo"
    if "@sha256:" in b:
        return "digest" if re.search(r"@sha256:[0-9a-f]{64}$", b) else "bad_digest"
    return "tag"


def soft_allowed(level, reason, path, orig, gen):
    """Changes tolerated at the given level (shown for review, but not blocking)."""
    if level == "strict":
        return False
    if reason == "namespace changed" and not (orig.get("metadata") or {}).get("namespace"):
        return True
    if reason == "labels changed" and path.startswith("$.metadata.labels"):
        return True
    if reason == "container image changed":
        kind = image_change(get_path(orig, path), get_path(gen, path))
        return kind == "tag" or (level == "lenient" and kind == "digest")
    return False


def disallowed_changes(orig, gen, level="strict"):
    """Changed paths that are NOT security settings (and not tolerated at this level),
    as (friendly reason, path)."""
    out = []
    for p in diff_paths(orig, gen):
        if _ALLOWED.search(p.lstrip("$.")):
            continue
        reason = next((txt for pat, txt in FRIENDLY if re.search(pat, p)), "changed outside security settings")
        if soft_allowed(level, reason, p, orig, gen):
            continue
        out.append((reason, p))
    return out


def preservation_violations(orig, gen, chart_docs=None, gen_path=None, level="standard"):
    reasons = []
    bad = disallowed_changes(orig, gen, level)
    seen = {}
    for reason, p in bad:
        seen.setdefault(reason, []).append(p)
    for reason, paths in seen.items():
        more = f" (+{len(paths) - 2} more)" if len(paths) > 2 else ""
        reasons.append(f"P1 {reason}: {', '.join(paths[:2])}{more}")
    if (orig or {}).get("kind") in WORKLOAD_KINDS:
        po, pg = pod_spec(orig), pod_spec(gen)
        if pg.get("automountServiceAccountToken") is False and po.get("automountServiceAccountToken") is not False \
                and sa_has_rbac(orig, chart_docs):
            reasons.append("P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions")
    valid = kubeconform_ok(gen_path)
    if valid is False:
        reasons.append("P3 repaired YAML is not valid Kubernetes (kubeconform -strict)")
    sc = size_change_pct(orig, gen)
    if sc <= -20:
        reasons.append(f"P4 YAML shrank by {-sc}%")
    return reasons

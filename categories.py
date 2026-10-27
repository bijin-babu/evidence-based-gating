"""Map scanner rule IDs and titles onto shared misconfiguration categories.

Different scanners name the same problem differently (e.g. Checkov CKV_K8S_21,
Kubescape C-0061 and Trivy KSV110 all mean "workload in the default namespace").
Majority voting is only possible once findings share a category, so every finding
is mapped here: first by an explicit rule-ID table, then by keywords in the title.
Findings that match neither are kept as "unmapped:<rule id>" and reported, never
silently dropped.
"""
import re

# Fields of a Kubernetes resource that a fix for each category is expected to touch.
# Used by the evaluation to decide whether a change was related to the finding.
CATEGORY_PATHS = {
    "network_policy": [],                       # needs another resource; nothing inside this one
    "default_namespace": ["metadata.namespace"],
    "resource_limits": ["resources"],
    "readonly_rootfs": ["securityContext"],
    "privilege_escalation": ["securityContext"],
    "privileged": ["securityContext"],
    "capabilities": ["securityContext"],
    "run_as_non_root": ["securityContext"],
    "run_as_high_uid": ["securityContext"],
    "seccomp": ["securityContext", "annotations"],
    "security_context": ["securityContext"],
    "host_namespaces": ["hostPID", "hostIPC", "hostNetwork"],
    "sa_token": ["automountServiceAccountToken"],
    "secrets_in_env": ["env", "volumes", "volumeMounts"],
    "image_digest": ["image"],
    "image_tag": ["image"],
    "image_pull_policy": ["imagePullPolicy"],
    "probes": ["livenessProbe", "readinessProbe"],
}

# Categories whose fix needs a separate Kubernetes object (cannot be fixed in place).
CROSS_RESOURCE = {"network_policy"}

# Categories whose usual fix changes identity, image or credentials of the workload.
# The pilot showed these are where scanner-satisfying fixes break things.
RISKY = {"default_namespace", "image_digest", "image_tag", "secrets_in_env"}

CHECKOV_IDS = {
    "CKV_K8S_8": "probes", "CKV_K8S_9": "probes",
    "CKV_K8S_10": "resource_limits", "CKV_K8S_11": "resource_limits",
    "CKV_K8S_12": "resource_limits", "CKV_K8S_13": "resource_limits",
    "CKV_K8S_14": "image_tag", "CKV_K8S_15": "image_pull_policy",
    "CKV_K8S_16": "privileged",
    "CKV_K8S_17": "host_namespaces", "CKV_K8S_18": "host_namespaces", "CKV_K8S_19": "host_namespaces",
    "CKV_K8S_20": "privilege_escalation", "CKV_K8S_21": "default_namespace",
    "CKV_K8S_22": "readonly_rootfs",
    "CKV_K8S_6": "run_as_non_root", "CKV_K8S_23": "run_as_non_root",
    "CKV_K8S_25": "capabilities", "CKV_K8S_28": "capabilities",
    "CKV_K8S_37": "capabilities", "CKV_K8S_39": "capabilities",
    "CKV_K8S_29": "security_context", "CKV_K8S_30": "security_context",
    "CKV_K8S_31": "seccomp", "CKV_K8S_32": "seccomp",
    "CKV_K8S_35": "secrets_in_env", "CKV_K8S_38": "sa_token",
    "CKV_K8S_40": "run_as_high_uid", "CKV_K8S_43": "image_digest",
    "CKV2_K8S_6": "network_policy",
}

KUBESCAPE_IDS = {
    "C-0004": "resource_limits", "C-0009": "resource_limits", "C-0050": "resource_limits",
    "C-0268": "resource_limits", "C-0269": "resource_limits",
    "C-0270": "resource_limits", "C-0271": "resource_limits",
    "C-0017": "readonly_rootfs", "C-0016": "privilege_escalation", "C-0057": "privileged",
    "C-0013": "run_as_non_root", "C-0046": "capabilities", "C-0055": "seccomp",
    "C-0211": "security_context", "C-0038": "host_namespaces", "C-0041": "host_namespaces",
    "C-0034": "sa_token", "C-0190": "sa_token", "C-0207": "secrets_in_env",
    "C-0061": "default_namespace", "C-0260": "network_policy", "C-0030": "network_policy",
    "C-0075": "image_pull_policy", "C-0018": "probes", "C-0056": "probes",
}

TRIVY_IDS = {
    "KSV001": "privilege_escalation", "KSV003": "capabilities", "KSV005": "capabilities",
    "KSV022": "capabilities", "KSV106": "capabilities",
    "KSV011": "resource_limits", "KSV015": "resource_limits",
    "KSV016": "resource_limits", "KSV018": "resource_limits",
    "KSV012": "run_as_non_root", "KSV013": "image_tag", "KSV014": "readonly_rootfs",
    "KSV017": "privileged", "KSV020": "run_as_high_uid", "KSV021": "run_as_high_uid",
    "KSV030": "seccomp", "KSV104": "seccomp",
    "KSV008": "host_namespaces", "KSV009": "host_namespaces", "KSV010": "host_namespaces",
    "KSV110": "default_namespace", "KSV036": "sa_token", "KSV118": "security_context",
}

# KICS query IDs from your own crosswalk (scanner_crosswalk_candidates.csv)
KICS_IDS = {
    "ca469dd4-c736-448f-8ac1-30a642705e0a": "resource_limits", "4ac0e2b7-d2d2-4af7-8799-e8de6721ccda": "resource_limits",
    "229588ef-8fde-40c8-8756-f4f2b5825ded": "resource_limits", "b14d1bc4-a208-45db-92f0-e21f8e2588e9": "resource_limits",
    "caa3479d-885d-4882-9aac-95e5e78ef5c2": "image_pull_policy", "611ab018-c4aa-4ba2-b0f6-a448337509a6": "default_namespace",
    "dbbc6705-d541-43b0-b166-dd4be8208b54": "capabilities", "f377b83e-bd07-4f48-a591-60c82b14a78b": "seccomp",
    "3d658f8b-d988-41a0-a841-40043121de1e": "secrets_in_env", "48471392-d4d0-47c0-b135-cdec95eb3eef": "sa_token",
    "02323c00-cdc3-4fdc-a310-4f2b3e7a1660": "run_as_high_uid", "7c81d34c-8e5a-402b-9798-9f442630e678": "image_digest",
    "ade74944-a674-4e00-859e-c6eab5bde441": "probes", "a659f3b5-9bf0-438a-bd9a-7d3a6427f1e3": "probes",
}

ID_TABLES = {"checkov": CHECKOV_IDS, "kubescape": KUBESCAPE_IDS, "trivy": TRIVY_IDS, "kics": KICS_IDS}

# Order matters: more specific patterns first.
KEYWORDS = [
    ("network_policy", r"network ?polic|ingress and egress"),
    ("default_namespace", r"default namespace"),
    ("privilege_escalation", r"privilege escalation"),
    ("privileged", r"privileged"),
    ("readonly_rootfs", r"read.?only root|immutable (container )?file ?system"),
    ("sa_token", r"service ?account tokens?|automount"),
    ("secrets_in_env", r"secrets? as (env|files?)|secrets? .*environment variable"),
    ("run_as_high_uid", r"high uid|low uid|uid .*(10000|high)|runasuser|runasgroup"),
    ("run_as_non_root", r"non.?root|root containers?|run as root"),
    ("host_namespaces", r"host ?(pid|ipc|network)|hostnetwork|hostpid|hostipc"),
    ("capabilities", r"capabilit|net_raw|sys_admin"),
    ("seccomp", r"seccomp|linux hardening"),
    ("security_context", r"security ?context"),
    ("image_digest", r"digest"),
    ("image_tag", r"latest tag|image tag|:latest"),
    ("image_pull_policy", r"pull ?policy"),
    ("resource_limits", r"(cpu|memory).*(limit|request)|resource limits?"),
    ("probes", r"liveness|readiness"),
]


def categorize(scanner: str, rule_id: str, title: str = "") -> str:
    table = ID_TABLES.get(scanner, {})
    if rule_id in table:
        return table[rule_id]
    text = (title or "").lower()
    for cat, pattern in KEYWORDS:
        if re.search(pattern, text):
            return cat
    return f"unmapped:{rule_id}"

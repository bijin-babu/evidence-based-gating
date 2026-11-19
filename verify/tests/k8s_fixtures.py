import copy


def deployment(**pod):
    """A small, realistic Deployment; keyword arguments are merged into the pod spec."""
    d = {
        "apiVersion": "apps/v1", "kind": "Deployment",
        "metadata": {"name": "web", "labels": {"app": "web"}},
        "spec": {
            "replicas": 1,
            "selector": {"matchLabels": {"app": "web"}},
            "template": {
                "metadata": {"labels": {"app": "web"}},
                "spec": {
                    "serviceAccountName": "web-sa",
                    "containers": [{
                        "name": "app", "image": "nginx:1.25",
                        "command": ["nginx"], "args": ["-g", "daemon off;"],
                        "env": [{"name": "MODE", "value": "prod"}],
                        "ports": [{"containerPort": 80}],
                        "volumeMounts": [{"name": "data", "mountPath": "/data"}],
                    }],
                    "volumes": [{"name": "data", "emptyDir": {}}],
                },
            },
        },
    }
    d["spec"]["template"]["spec"].update(pod)
    return d


def pod_of(d):
    return d["spec"]["template"]["spec"]


def container(d, i=0):
    return pod_of(d)["containers"][i]


def clone(d):
    return copy.deepcopy(d)


RBAC_FOR_WEB_SA = [{"kind": "RoleBinding", "metadata": {"name": "rb"},
                    "subjects": [{"kind": "ServiceAccount", "name": "web-sa"}],
                    "roleRef": {"kind": "Role", "name": "reader"}}]

SECURE_CTX = {"runAsNonRoot": True, "allowPrivilegeEscalation": False,
              "readOnlyRootFilesystem": True, "capabilities": {"drop": ["ALL"]}}

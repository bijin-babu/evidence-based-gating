# case_053 · Deployment `my-volsync`
*px_large_baseline_secpatch · proposed repair from px_large_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- container kube-rbac-proxy: livenessProbe
- container kube-rbac-proxy: readinessProbe
- container manager: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (8):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers[0].image`
- `$.spec.template.spec.containers[1].args[3]`
- `$.spec.template.spec.containers[1].args[4]`
- `$.spec.template.spec.containers[1].args[5]`
- `$.spec.template.spec.containers[1].args[6]`
- `$.spec.template.spec.containers[1].args[7]`

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[1].imagePullPolicy` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -21,4 +21,5 @@
       annotations:
         kubectl.kubernetes.io/default-container: manager
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         control-plane: my-volsync-controller
@@ -56,4 +57,16 @@
             cpu: 5m
             memory: 64Mi
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8443
+          initialDelaySeconds: 15
+          periodSeconds: 20
+        readinessProbe:
+          httpGet:
+            path: /readyz
+            port: 8443
+          initialDelaySeconds: 5
+          periodSeconds: 10
       - name: manager
         args:
@@ -70,5 +83,5 @@
         - /manager
         image: quay.io/backube/volsync:0.10.0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         livenessProbe:
           httpGet:
```

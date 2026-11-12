# case_008 · Deployment `my-consul-consul-webhook-cert-manager`
*px_large_together_secpatch · proposed repair from px_large_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container webhook-cert-manager: securityContext
- container webhook-cert-manager: livenessProbe
- container webhook-cert-manager: readinessProbe
- container webhook-cert-manager: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (3):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers[0].command[2]`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 10 | 1 |
| kics | 11 | 4 |
| kubescape | 13 | 7 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities.add` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -43,14 +43,12 @@
         securityContext:
           allowPrivilegeEscalation: false
-          readOnlyRootFilesystem: true
           capabilities:
             drop:
             - ALL
-            add:
-            - NET_BIND_SERVICE
+          readOnlyRootFilesystem: true
           runAsNonRoot: true
+          runAsUser: 10000
           seccompProfile:
             type: RuntimeDefault
-          runAsUser: 100
         resources:
           limits:
@@ -63,4 +61,17 @@
         - name: config
           mountPath: /bootstrap/config
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 3
+          periodSeconds: 3
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 3
+          periodSeconds: 3
+        imagePullPolicy: Always
       terminationGracePeriodSeconds: 10
       serviceAccountName: my-consul-consul-webhook-cert-manager
@@ -69,2 +80,7 @@
         configMap:
           name: my-consul-consul-webhook-cert-manager-config
+      securityContext:
+        fsGroup: 2000
+        runAsGroup: 3000
+        runAsNonRoot: true
+        runAsUser: 10000
```

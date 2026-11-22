# case_054 · Pod `my-hydra-test-connection`
*px_large2_baseline_secpatch · proposed repair from px_large2_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container healthcheck-ready: securityContext
- container healthcheck-ready: resources
- container healthcheck-ready: livenessProbe
- container healthcheck-ready: readinessProbe
- container healthcheck-ready: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (1):** review these by hand if they are needed

- `$.metadata.namespace`

## What changed

| Path | Type |
|---|---|
| `$.spec.automountServiceAccountToken` | security setting |
| `$.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.containers[0].livenessProbe` | security setting |
| `$.spec.containers[0].readinessProbe` | security setting |
| `$.spec.containers[0].resources` | security setting |
| `$.spec.containers[0].securityContext` | security setting |
| `$.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -20,3 +20,37 @@
     args:
     - my-hydra-admin:4445/health/ready
+    securityContext:
+      runAsNonRoot: true
+      runAsUser: 1000
+      readOnlyRootFilesystem: true
+      capabilities:
+        drop:
+        - ALL
+      allowPrivilegeEscalation: false
+    resources:
+      requests:
+        cpu: 100m
+        memory: 128Mi
+      limits:
+        cpu: 200m
+        memory: 256Mi
+    livenessProbe:
+      httpGet:
+        path: /health/ready
+        port: 4445
+      initialDelaySeconds: 5
+      periodSeconds: 10
+    readinessProbe:
+      httpGet:
+        path: /health/ready
+        port: 4445
+      initialDelaySeconds: 5
+      periodSeconds: 10
+    imagePullPolicy: Always
   restartPolicy: Never
+  securityContext:
+    runAsNonRoot: true
+    runAsUser: 1000
+    seccompProfile:
+      type: RuntimeDefault
+  automountServiceAccountToken: false
```

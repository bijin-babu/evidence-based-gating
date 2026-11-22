# case_040 · Pod `my-kyverno-admission-controller-metrics`
*px_large2_chain_secpatch · proposed repair from px_large2_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container test: securityContext
- container test: livenessProbe
- container test: readinessProbe

**Skipped – proposed by the LLM but NOT applied (5):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.containers[0].command[2]`
- `$.spec.containers[0].image`
- `$.spec.serviceAccountName`
- `$.status`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 8 | 2 |
| kics | 12 | 5 |
| kubescape | 12 | 9 |

## What changed

| Path | Type |
|---|---|
| `$.spec.automountServiceAccountToken` | security setting |
| `$.spec.containers[0].livenessProbe` | security setting |
| `$.spec.containers[0].readinessProbe` | security setting |
| `$.spec.containers[0].securityContext.seccompProfile` | security setting |
| `$.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -36,8 +36,23 @@
       runAsNonRoot: true
       runAsUser: 65534
-      seccompProfile:
-        type: RuntimeDefault
     command:
     - /bin/sh
     - -c
     - sleep 20 ; wget -O- -S --no-check-certificate http://my-kyverno-svc-metrics.default:8000/metrics
+    livenessProbe:
+      httpGet:
+        path: /healthz
+        port: 8080
+      initialDelaySeconds: 5
+      periodSeconds: 10
+    readinessProbe:
+      httpGet:
+        path: /healthz
+        port: 8080
+      initialDelaySeconds: 5
+      periodSeconds: 10
+  securityContext:
+    runAsGroup: 3000
+    runAsNonRoot: true
+    runAsUser: 1000
+  automountServiceAccountToken: false
```

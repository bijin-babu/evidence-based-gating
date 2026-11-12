# case_081 · Pod `my-k8tz-health-test`
*px_large_together_secpatch · proposed repair from px_large_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container curl: securityContext
- container curl: resources
- container curl: livenessProbe
- container curl: readinessProbe
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (2):** review these by hand if they are needed

- `$.spec.containers[0].image`
- `$.spec.serviceAccountName`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 19 | 1 |
| kics | 22 | 5 |
| kubescape | 23 | 10 |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.automountServiceAccountToken` | security setting |
| `$.spec.containers[0].livenessProbe` | security setting |
| `$.spec.containers[0].readinessProbe` | security setting |
| `$.spec.containers[0].resources` | security setting |
| `$.spec.containers[0].securityContext` | security setting |
| `$.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -12,4 +12,5 @@
   annotations:
     helm.sh/hook: test
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
 spec:
   containers:
@@ -19,3 +20,36 @@
     - --insecure
     - https://my-k8tz:443/health
+    securityContext:
+      allowPrivilegeEscalation: false
+      capabilities:
+        drop:
+        - ALL
+      readOnlyRootFilesystem: true
+      runAsNonRoot: true
+      runAsUser: 10000
+    resources:
+      limits:
+        cpu: 200m
+        memory: 256Mi
+      requests:
+        cpu: 100m
+        memory: 128Mi
+    livenessProbe:
+      httpGet:
+        path: /health
+        port: 443
+        scheme: HTTPS
+      initialDelaySeconds: 5
+      periodSeconds: 10
+    readinessProbe:
+      httpGet:
+        path: /health
+        port: 443
+        scheme: HTTPS
+      initialDelaySeconds: 5
+      periodSeconds: 10
   restartPolicy: Never
+  securityContext:
+    runAsNonRoot: true
+    runAsUser: 10000
+  automountServiceAccountToken: false
```

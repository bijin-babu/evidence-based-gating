# case_139 · Pod `my-signoz-query-service-test-connection`
*px_large_chain_secpatch · proposed repair from px_large_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container wget: securityContext
- container wget: resources
- container wget: livenessProbe
- container wget: readinessProbe
- annotation container.apparmor.security.beta.kubernetes.io/wget
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (4):** review these by hand if they are needed

- `$.metadata.labels.app.kubernetes.io/part-of`
- `$.metadata.namespace`
- `$.spec.containers[0].image`
- `$.spec.serviceAccountName`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 20 | 1 |
| kics | 22 | 3 |
| kubescape | 24 | 8 |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations.container.apparmor.security.beta.kubernetes.io/wget` | security setting |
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
@@ -12,4 +12,6 @@
   annotations:
     helm.sh/hook: test-success
+    container.apparmor.security.beta.kubernetes.io/wget: runtime/default
+    seccomp.security.alpha.kubernetes.io/pod: docker/default
 spec:
   containers:
@@ -20,3 +22,38 @@
     args:
     - http://my-signoz-query-service:8080/api/v1/health?live=1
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
+        cpu: 100m
+        memory: 128Mi
+      requests:
+        cpu: 50m
+        memory: 64Mi
+    livenessProbe:
+      httpGet:
+        path: /healthz
+        port: 8080
+      initialDelaySeconds: 3
+      periodSeconds: 3
+    readinessProbe:
+      httpGet:
+        path: /healthz
+        port: 8080
+      initialDelaySeconds: 3
+      periodSeconds: 3
   restartPolicy: Never
+  securityContext:
+    runAsNonRoot: true
+    runAsUser: 10000
+    seLinuxOptions:
+      level: s0
+    seccompProfile:
+      type: RuntimeDefault
+  automountServiceAccountToken: false
```

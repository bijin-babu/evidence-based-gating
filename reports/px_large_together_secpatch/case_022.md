# case_022 · Pod `my-zammad-test-connection`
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
- container wget: securityContext
- container wget: resources
- container wget: livenessProbe
- container wget: readinessProbe
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (4):** review these by hand if they are needed

- `$.metadata.annotations.helm.sh/hook`
- `$.metadata.namespace`
- `$.spec.containers[0].image`
- `$.spec.serviceAccountName`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 20 | 1 |
| kics | 22 | 4 |
| kubescape | 24 | 8 |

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
@@ -11,4 +11,5 @@
   annotations:
     helm.sh/hook: test
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
 spec:
   containers:
@@ -19,3 +20,39 @@
     args:
     - my-zammad-nginx:8080
+    securityContext:
+      allowPrivilegeEscalation: false
+      capabilities:
+        drop:
+        - ALL
+      readOnlyRootFilesystem: true
+      runAsNonRoot: true
+      runAsUser: 10001
+    resources:
+      limits:
+        cpu: 500m
+        memory: 512Mi
+      requests:
+        cpu: 250m
+        memory: 256Mi
+    livenessProbe:
+      httpGet:
+        path: /
+        port: 8080
+      initialDelaySeconds: 5
+      periodSeconds: 10
+    readinessProbe:
+      httpGet:
+        path: /
+        port: 8080
+      initialDelaySeconds: 5
+      periodSeconds: 10
   restartPolicy: Never
+  securityContext:
+    runAsNonRoot: true
+    runAsUser: 10001
+    seccompProfile:
+      type: RuntimeDefault
+    sysctls:
+    - name: net.ipv4.ip_local_port_range
+      value: 1024 65535
+  automountServiceAccountToken: false
```

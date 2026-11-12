# case_114 · Pod `grafana-agent-test-probe`
*px_large_chain_secpatch · proposed repair from px_large_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container busybox: securityContext
- container busybox: resources
- container busybox: livenessProbe
- container busybox: readinessProbe
- container sleep: securityContext
- container sleep: resources

**Skipped – proposed by the LLM but NOT applied (6):** review these by hand if they are needed

- `$.metadata.labels`
- `$.metadata.namespace`
- `$.spec.containers[0].image`
- `$.spec.initContainers[0].image`
- `$.spec.networkPolicy`
- `$.spec.serviceAccountName`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 20 | 1 |
| kics | 22 | 5 |
| kubescape | 25 | 7 |

## What changed

| Path | Type |
|---|---|
| `$.spec.automountServiceAccountToken` | security setting |
| `$.spec.containers[0].livenessProbe` | security setting |
| `$.spec.containers[0].readinessProbe` | security setting |
| `$.spec.containers[0].resources` | security setting |
| `$.spec.containers[0].securityContext` | security setting |
| `$.spec.initContainers[0].resources` | security setting |
| `$.spec.initContainers[0].securityContext` | security setting |
| `$.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -15,4 +15,31 @@
     args:
     - grafana-agent-test-operated:8080/-/healthy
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
+        cpu: 200m
+        memory: 256Mi
+      requests:
+        cpu: 100m
+        memory: 128Mi
+    livenessProbe:
+      httpGet:
+        path: /-/healthy
+        port: 8080
+      initialDelaySeconds: 5
+      periodSeconds: 10
+    readinessProbe:
+      httpGet:
+        path: /-/healthy
+        port: 8080
+      initialDelaySeconds: 5
+      periodSeconds: 10
   initContainers:
   - name: sleep
@@ -21,3 +48,29 @@
     - sleep
     - '60'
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
+        cpu: 100m
+        memory: 128Mi
+      requests:
+        cpu: 50m
+        memory: 64Mi
   restartPolicy: Never
+  securityContext:
+    runAsNonRoot: true
+    runAsUser: 10001
+    seLinuxOptions:
+      level: s0
+    seccompProfile:
+      type: RuntimeDefault
+    sysctls:
+    - name: kernel.msgmax
+      value: '65536'
+  automountServiceAccountToken: false
```

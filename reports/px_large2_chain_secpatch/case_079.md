# case_079 · Pod `my-vertical-pod-autoscaler-tests`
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
- container tests: securityContext
- container tests: resources
- container tests: livenessProbe
- container tests: readinessProbe
- container tests: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (5):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.hostIPC`
- `$.spec.hostNetwork`
- `$.spec.hostPID`
- `$.spec.serviceAccountName`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 20 | 1 |
| kics | 22 | 5 |
| kubescape | 23 | 8 |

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
@@ -16,5 +16,5 @@
   - name: tests
     image: ghcr.io/cowboysysop/pytest:1.0.41
-    imagePullPolicy: IfNotPresent
+    imagePullPolicy: Always
     volumeMounts:
     - name: tests
@@ -25,4 +25,33 @@
       readOnly: true
     workingDir: /tests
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
+        memory: 256Mi
+      requests:
+        cpu: 100m
+        memory: 128Mi
+    livenessProbe:
+      exec:
+        command:
+        - cat
+        - /tmp/healthy
+      initialDelaySeconds: 5
+      periodSeconds: 5
+    readinessProbe:
+      exec:
+        command:
+        - cat
+        - /tmp/healthy
+      initialDelaySeconds: 5
+      periodSeconds: 5
   restartPolicy: Never
   volumes:
@@ -33,2 +62,25 @@
     secret:
       secretName: my-vertical-pod-autoscaler-admission-controller-tls
+  securityContext:
+    runAsNonRoot: true
+    runAsUser: 10001
+    seccompProfile:
+      type: RuntimeDefault
+    sysctls:
+    - name: kernel.msgmax
+      value: '65536'
+    - name: kernel.msgmnb
+      value: '64'
+    - name: kernel.msgmni
+      value: '32'
+    - name: kernel.shmall
+      value: '1073741824'
+    - name: kernel.shmmax
+      value: '1073741824'
+    - name: kernel.shmmni
+      value: '4096'
+    - name: net.core.rmem_max
+      value: '16777216'
+    - name: net.core.wmem_max
+      value: '16777216'
+  automountServiceAccountToken: false
```

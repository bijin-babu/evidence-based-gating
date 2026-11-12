# case_107 · Pod `my-confluence-shared-home-permissions-test`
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
- container test: securityContext
- container test: resources
- container test: livenessProbe
- container test: readinessProbe

**Skipped – proposed by the LLM but NOT applied (4):** review these by hand if they are needed

- `$.metadata.labels.app.kubernetes.io/component`
- `$.metadata.namespace`
- `$.spec.containers[0].image`
- `$.spec.serviceAccountName`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 1 |
| kics | 21 | 5 |
| kubescape | 23 | 7 |

## What changed

| Path | Type |
|---|---|
| `$.spec.automountServiceAccountToken` | security setting |
| `$.spec.containers[0].livenessProbe` | security setting |
| `$.spec.containers[0].readinessProbe` | security setting |
| `$.spec.containers[0].resources` | security setting |
| `$.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -18,6 +18,12 @@
     imagePullPolicy: IfNotPresent
     securityContext:
-      runAsUser: 2002
+      allowPrivilegeEscalation: false
+      capabilities:
+        drop:
+        - ALL
+      readOnlyRootFilesystem: true
       runAsGroup: 2002
+      runAsNonRoot: true
+      runAsUser: 10000
     volumeMounts:
     - name: shared-home
@@ -37,6 +43,37 @@
 
       '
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
+        - /tmp/ready
+      initialDelaySeconds: 5
+      periodSeconds: 5
   volumes:
   - name: shared-home
     emptyDir: {}
   restartPolicy: Never
+  securityContext:
+    fsGroup: 2000
+    runAsGroup: 3000
+    runAsUser: 10000
+    seccompProfile:
+      type: RuntimeDefault
+    sysctls:
+    - name: kernel.msgmax
+      value: '65536'
+  automountServiceAccountToken: false
```

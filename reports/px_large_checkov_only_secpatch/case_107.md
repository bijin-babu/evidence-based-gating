# case_107 · Pod `my-confluence-shared-home-permissions-test`
*px_large_checkov_only_secpatch · proposed repair from px_large_checkov_only_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container test: securityContext
- container test: resources
- container test: livenessProbe
- container test: readinessProbe
- container test: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (1):** review these by hand if they are needed

- `$.metadata.namespace`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 1 |

## What changed

| Path | Type |
|---|---|
| `$.spec.automountServiceAccountToken` | security setting |
| `$.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.containers[0].livenessProbe` | security setting |
| `$.spec.containers[0].readinessProbe` | security setting |
| `$.spec.containers[0].resources` | security setting |
| `$.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -16,8 +16,13 @@
   - name: test
     image: debian:stable-slim
-    imagePullPolicy: IfNotPresent
+    imagePullPolicy: Always
     securityContext:
-      runAsUser: 2002
+      allowPrivilegeEscalation: false
+      capabilities:
+        drop:
+        - ALL
+      readOnlyRootFilesystem: true
       runAsGroup: 2002
+      runAsUser: 10002
     volumeMounts:
     - name: shared-home
@@ -37,6 +42,32 @@
 
       '
+    resources:
+      limits:
+        cpu: 500m
+        memory: 128Mi
+      requests:
+        cpu: 250m
+        memory: 64Mi
+    livenessProbe:
+      exec:
+        command:
+        - cat
+        - /tmp/healthy
+      initialDelaySeconds: 15
+      periodSeconds: 20
+    readinessProbe:
+      exec:
+        command:
+        - cat
+        - /tmp/healthy
+      initialDelaySeconds: 5
+      periodSeconds: 10
   volumes:
   - name: shared-home
     emptyDir: {}
   restartPolicy: Never
+  securityContext:
+    runAsUser: 10001
+    seccompProfile:
+      type: RuntimeDefault
+  automountServiceAccountToken: false
```

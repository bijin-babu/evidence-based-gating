# case_023 · Pod `airbyte-minio-create-bucket`
*px_large2_checkov_only_secpatch · proposed repair from px_large2_checkov_only_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container minio-mc: securityContext
- container minio-mc: resources
- container minio-mc: livenessProbe
- container minio-mc: readinessProbe

**Skipped – proposed by the LLM but NOT applied (4):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.containers[0].image`
- `$.spec.containers[0].volumeMounts`
- `$.spec.volumes`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 14 | 2 |

## What changed

| Path | Type |
|---|---|
| `$.spec.automountServiceAccountToken` | security setting |
| `$.spec.containers[0].livenessProbe` | security setting |
| `$.spec.containers[0].readinessProbe` | security setting |
| `$.spec.containers[0].resources` | security setting |
| `$.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -10,4 +10,5 @@
   securityContext:
     fsGroup: 1000
+    runAsUser: 10000
   containers:
   - name: minio-mc
@@ -23,11 +24,11 @@
     securityContext:
       allowPrivilegeEscalation: false
-      runAsNonRoot: true
-      runAsUser: 1000
-      runAsGroup: 1000
-      readOnlyRootFilesystem: false
       capabilities:
         drop:
         - ALL
+      readOnlyRootFilesystem: true
+      runAsGroup: 1000
+      runAsNonRoot: true
+      runAsUser: 10000
       seccompProfile:
         type: RuntimeDefault
@@ -48,2 +49,24 @@
           name: my-airbyte-airbyte-env
           key: MINIO_ENDPOINT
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
+  automountServiceAccountToken: false
```

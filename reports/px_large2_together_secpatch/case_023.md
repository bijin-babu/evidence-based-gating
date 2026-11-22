# case_023 · Pod `airbyte-minio-create-bucket`
*px_large2_together_secpatch · proposed repair from px_large2_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container minio-mc: securityContext
- container minio-mc: resources
- container minio-mc: livenessProbe
- container minio-mc: readinessProbe

**Skipped – proposed by the LLM but NOT applied (7):** review these by hand if they are needed

- `$.metadata.labels`
- `$.metadata.namespace`
- `$.spec.containers[0].command[2]`
- `$.spec.containers[0].image`
- `$.spec.containers[0].volumeMounts`
- `$.spec.serviceAccountName`
- `$.spec.volumes`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 14 | 2 |
| kics | 17 | 5 |
| kubescape | 22 | 9 |

## What changed

| Path | Type |
|---|---|
| `$.spec.automountServiceAccountToken` | security setting |
| `$.spec.containers[0].livenessProbe` | security setting |
| `$.spec.containers[0].readinessProbe` | security setting |
| `$.spec.containers[0].resources` | security setting |
| `$.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.containers[0].securityContext.runAsGroup` | security setting |
| `$.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.securityContext.fsGroup` | security setting |
| `$.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -9,5 +9,6 @@
   restartPolicy: OnFailure
   securityContext:
-    fsGroup: 1000
+    fsGroup: 10000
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
+      runAsGroup: 10000
+      runAsNonRoot: true
+      runAsUser: 10000
       seccompProfile:
         type: RuntimeDefault
@@ -48,2 +49,26 @@
           name: my-airbyte-airbyte-env
           key: MINIO_ENDPOINT
+    resources:
+      limits:
+        cpu: 200m
+        memory: 256Mi
+      requests:
+        cpu: 100m
+        memory: 128Mi
+    livenessProbe:
+      exec:
+        command:
+        - /bin/sh
+        - -c
+        - /usr/bin/mc alias list myminio
+      initialDelaySeconds: 15
+      periodSeconds: 20
+    readinessProbe:
+      exec:
+        command:
+        - /bin/sh
+        - -c
+        - /usr/bin/mc alias list myminio
+      initialDelaySeconds: 5
+      periodSeconds: 10
+  automountServiceAccountToken: false
```

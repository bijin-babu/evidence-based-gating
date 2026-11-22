# case_023 · Pod `airbyte-minio-create-bucket`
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
- container minio-mc: securityContext
- container minio-mc: resources
- container minio-mc: livenessProbe
- container minio-mc: readinessProbe
- container minio-mc: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (10):** review these by hand if they are needed

- `$.metadata.labels`
- `$.metadata.namespace`
- `$.spec.containers[0].command[2]`
- `$.spec.containers[0].env.length`
- `$.spec.containers[0].env[0].name`
- `$.spec.containers[0].env[0].valueFrom.configMapKeyRef`
- `$.spec.containers[0].env[0].valueFrom.secretKeyRef`
- `$.spec.containers[0].volumeMounts`
- `$.spec.serviceAccountName`
- `$.spec.volumes`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 14 | 1 |
| kics | 17 | 4 |
| kubescape | 22 | 6 |

## What changed

| Path | Type |
|---|---|
| `$.spec.automountServiceAccountToken` | security setting |
| `$.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.containers[0].livenessProbe` | security setting |
| `$.spec.containers[0].readinessProbe` | security setting |
| `$.spec.containers[0].resources` | security setting |
| `$.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.containers[0].securityContext.runAsGroup` | security setting |
| `$.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.containers[0].securityContext.seLinuxOptions` | security setting |
| `$.spec.securityContext.fsGroup` | security setting |
| `$.spec.securityContext.runAsGroup` | security setting |
| `$.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.securityContext.runAsUser` | security setting |
| `$.spec.securityContext.seLinuxOptions` | security setting |
| `$.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -9,5 +9,12 @@
   restartPolicy: OnFailure
   securityContext:
-    fsGroup: 1000
+    fsGroup: 10000
+    runAsGroup: 10000
+    runAsNonRoot: true
+    runAsUser: 10000
+    seLinuxOptions:
+      level: sandbox
+    seccompProfile:
+      type: RuntimeDefault
   containers:
   - name: minio-mc
@@ -23,11 +30,13 @@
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
+      seLinuxOptions:
+        level: sandbox
       seccompProfile:
         type: RuntimeDefault
@@ -48,2 +57,27 @@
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
+      initialDelaySeconds: 5
+      periodSeconds: 10
+    readinessProbe:
+      exec:
+        command:
+        - /bin/sh
+        - -c
+        - /usr/bin/mc alias list myminio
+      initialDelaySeconds: 5
+      periodSeconds: 10
+    imagePullPolicy: Always
+  automountServiceAccountToken: false
```

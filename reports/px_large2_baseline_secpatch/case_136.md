# case_136 · Pod `my-airbyte-airbyte-bootloader`
*px_large2_baseline_secpatch · proposed repair from px_large2_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container airbyte-bootloader-container: securityContext
- container airbyte-bootloader-container: resources
- container airbyte-bootloader-container: livenessProbe
- container airbyte-bootloader-container: readinessProbe
- container airbyte-bootloader-container: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (11):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.automountServiceAccountToken`
- `$.spec.containers[0].env[5].name`
- `$.spec.containers[0].env[5].valueFrom.configMapKeyRef`
- `$.spec.containers[0].env[5].valueFrom.secretKeyRef`
- `$.spec.containers[0].env[6].name`
- `$.spec.containers[0].env[6].valueFrom.secretKeyRef.key`
- `$.spec.containers[0].env[7].name`
- `$.spec.containers[0].env[7].valueFrom.configMapKeyRef`
- `$.spec.containers[0].env[7].valueFrom.secretKeyRef`
- `$.spec.containers[0].envFrom`

## What changed

| Path | Type |
|---|---|
| `$.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.containers[0].livenessProbe` | security setting |
| `$.spec.containers[0].readinessProbe` | security setting |
| `$.spec.containers[0].resources.limits.cpu` | security setting |
| `$.spec.containers[0].resources.limits.memory` | security setting |
| `$.spec.containers[0].resources.requests.cpu` | security setting |
| `$.spec.containers[0].resources.requests.memory` | security setting |
| `$.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -18,5 +18,5 @@
   - name: airbyte-bootloader-container
     image: airbyte/bootloader:0.64.4
-    imagePullPolicy: IfNotPresent
+    imagePullPolicy: Always
     env:
     - name: AIRBYTE_VERSION
@@ -61,6 +61,10 @@
           key: DATABASE_URL
     resources:
-      limits: {}
-      requests: {}
+      limits:
+        cpu: 500m
+        memory: 512Mi
+      requests:
+        cpu: 250m
+        memory: 256Mi
     securityContext:
       allowPrivilegeEscalation: false
@@ -68,10 +72,23 @@
         drop:
         - ALL
-      readOnlyRootFilesystem: false
+      readOnlyRootFilesystem: true
       runAsGroup: 1000
       runAsNonRoot: true
-      runAsUser: 1000
+      runAsUser: 10000
       seccompProfile:
         type: RuntimeDefault
+    livenessProbe:
+      httpGet:
+        path: /health
+        port: 8080
+      initialDelaySeconds: 30
+      periodSeconds: 10
+    readinessProbe:
+      httpGet:
+        path: /ready
+        port: 8080
+      initialDelaySeconds: 30
+      periodSeconds: 10
   securityContext:
     fsGroup: 1000
+    runAsUser: 10000
```

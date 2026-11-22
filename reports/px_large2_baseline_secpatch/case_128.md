# case_128 · Deployment `my-airbyte-server`
*px_large2_baseline_secpatch · proposed repair from px_large2_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container airbyte-server-container: securityContext
- container airbyte-server-container: resources
- container airbyte-server-container: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (2):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.cpu` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.memory` | security setting |
| `$.spec.template.spec.containers[0].resources.requests.cpu` | security setting |
| `$.spec.template.spec.containers[0].resources.requests.memory` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.fsGroup` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -28,5 +28,5 @@
       - name: airbyte-server-container
         image: airbyte/server:0.64.4
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         env:
         - name: LOG_LEVEL
@@ -261,6 +261,10 @@
           protocol: TCP
         resources:
-          limits: {}
-          requests: {}
+          limits:
+            cpu: 500m
+            memory: 1Gi
+          requests:
+            cpu: 250m
+            memory: 512Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -268,12 +272,13 @@
             drop:
             - ALL
-          readOnlyRootFilesystem: false
-          runAsGroup: 1000
+          readOnlyRootFilesystem: true
+          runAsGroup: 10000
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
           seccompProfile:
             type: RuntimeDefault
         volumeMounts: null
       securityContext:
-        fsGroup: 1000
+        fsGroup: 10000
+        runAsUser: 10000
       volumes: null
```

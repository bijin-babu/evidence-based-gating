# case_128 · Deployment `my-airbyte-server`
*px_large2_checkov_only_secpatch · proposed repair from px_large2_checkov_only_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- container airbyte-server-container: securityContext
- container airbyte-server-container: resources
- container airbyte-server-container: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (17):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers[0].env.length`
- `$.spec.template.spec.containers[0].env[35].name`
- `$.spec.template.spec.containers[0].env[35].valueFrom.configMapKeyRef`
- `$.spec.template.spec.containers[0].env[35].valueFrom.secretKeyRef`
- `$.spec.template.spec.containers[0].env[36].name`
- `$.spec.template.spec.containers[0].env[36].valueFrom.configMapKeyRef`
- `$.spec.template.spec.containers[0].env[36].valueFrom.secretKeyRef`
- `$.spec.template.spec.containers[0].env[37].name`
- `$.spec.template.spec.containers[0].env[37].valueFrom.configMapKeyRef.key`
- `$.spec.template.spec.containers[0].env[38].name`
- `$.spec.template.spec.containers[0].env[38].valueFrom.configMapKeyRef.key`
- `$.spec.template.spec.containers[0].env[39].name`
- `$.spec.template.spec.containers[0].env[39].valueFrom.configMapKeyRef.key`
- `$.spec.template.spec.containers[0].volumeMounts`
- `$.spec.template.spec.volumes`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 12 | 1 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.cpu` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.memory` | security setting |
| `$.spec.template.spec.containers[0].resources.requests.cpu` | security setting |
| `$.spec.template.spec.containers[0].resources.requests.memory` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |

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
@@ -268,8 +272,8 @@
             drop:
             - ALL
-          readOnlyRootFilesystem: false
+          readOnlyRootFilesystem: true
           runAsGroup: 1000
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
           seccompProfile:
             type: RuntimeDefault
```

# case_128 · Deployment `my-airbyte-server`
*px_large2_together_secpatch · proposed repair from px_large2_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container airbyte-server-container: securityContext
- container airbyte-server-container: resources
- container airbyte-server-container: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (22):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.strategy.rollingUpdate`
- `$.spec.strategy.type`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers[0].env[37].name`
- `$.spec.template.spec.containers[0].env[37].valueFrom.configMapKeyRef`
- `$.spec.template.spec.containers[0].env[37].valueFrom.secretKeyRef`
- `$.spec.template.spec.containers[0].env[38].name`
- `$.spec.template.spec.containers[0].env[38].valueFrom.configMapKeyRef`
- `$.spec.template.spec.containers[0].env[38].valueFrom.secretKeyRef`
- `$.spec.template.spec.containers[0].env[39].name`
- `$.spec.template.spec.containers[0].env[39].valueFrom.configMapKeyRef.key`
- `$.spec.template.spec.containers[0].env[40].name`
- `$.spec.template.spec.containers[0].env[40].valueFrom.configMapKeyRef.key`
- `$.spec.template.spec.containers[0].env[41].name`
- `$.spec.template.spec.containers[0].env[41].valueFrom.configMapKeyRef`
- `$.spec.template.spec.containers[0].env[41].valueFrom.secretKeyRef`
- `$.spec.template.spec.containers[0].env[42].name`
- `$.spec.template.spec.containers[0].env[42].valueFrom.configMapKeyRef`
- `$.spec.template.spec.containers[0].env[42].valueFrom.secretKeyRef`
- `$.spec.template.spec.containers[0].volumeMounts`
- `$.spec.template.spec.volumes`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 12 | 2 |
| kics | 14 | 5 |
| kubescape | 22 | 10 |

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

# case_066 · Deployment `my-camunda-platform-identity`
*px_large_checkov_only_secpatch · proposed repair from px_large_checkov_only_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod automountServiceAccountToken = false
- container camunda-platform: securityContext
- container camunda-platform: livenessProbe
- container camunda-platform: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (24):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.containers[0].env[0].name`
- `$.spec.template.spec.containers[0].env[0].value`
- `$.spec.template.spec.containers[0].env[0].valueFrom`
- `$.spec.template.spec.containers[0].env[1].name`
- `$.spec.template.spec.containers[0].env[1].value`
- `$.spec.template.spec.containers[0].env[1].valueFrom`
- `$.spec.template.spec.containers[0].env[2].name`
- `$.spec.template.spec.containers[0].env[2].value`
- `$.spec.template.spec.containers[0].env[2].valueFrom`
- `$.spec.template.spec.containers[0].env[3].name`
- `$.spec.template.spec.containers[0].env[3].value`
- `$.spec.template.spec.containers[0].env[3].valueFrom`
- `$.spec.template.spec.containers[0].env[8].name`
- `$.spec.template.spec.containers[0].env[8].value`
- `$.spec.template.spec.containers[0].env[8].valueFrom`
- `$.spec.template.spec.containers[0].env[15].name`
- `$.spec.template.spec.containers[0].env[15].value`
- `$.spec.template.spec.containers[0].env[15].valueFrom`
- `$.spec.template.spec.containers[0].env[21].name`
- `$.spec.template.spec.containers[0].env[21].value`
- `$.spec.template.spec.containers[0].env[21].valueFrom`
- `$.spec.template.spec.containers[0].volumeMounts.length`
- `$.spec.template.spec.volumes.length`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 10 | 1 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -44,11 +44,14 @@
       - name: camunda-platform
         image: camunda/identity:8.5.5
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
           allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
           privileged: false
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10000
           seccompProfile:
             type: RuntimeDefault
@@ -171,4 +174,14 @@
           mountPath: /app/config/application.yaml
           subPath: application.yaml
+        livenessProbe:
+          failureThreshold: 5
+          httpGet:
+            path: /actuator/health
+            port: metrics
+            scheme: HTTP
+          initialDelaySeconds: 30
+          periodSeconds: 30
+          successThreshold: 1
+          timeoutSeconds: 1
       volumes:
       - name: tmp
@@ -183,2 +196,3 @@
         seccompProfile:
           type: RuntimeDefault
+      automountServiceAccountToken: false
```

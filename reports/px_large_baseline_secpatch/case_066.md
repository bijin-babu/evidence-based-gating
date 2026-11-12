# case_066 · Deployment `my-camunda-platform-identity`
*px_large_baseline_secpatch · proposed repair from px_large_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod automountServiceAccountToken = false
- container camunda-platform: securityContext
- container camunda-platform: livenessProbe
- container camunda-platform: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (1):** review these by hand if they are needed

- `$.metadata.namespace`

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
@@ -44,5 +44,5 @@
       - name: camunda-platform
         image: camunda/identity:8.5.5
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
           allowPrivilegeEscalation: false
@@ -50,5 +50,8 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10001
+          capabilities:
+            drop:
+            - ALL
           seccompProfile:
             type: RuntimeDefault
@@ -171,4 +174,14 @@
           mountPath: /app/config/application.yaml
           subPath: application.yaml
+        livenessProbe:
+          failureThreshold: 3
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

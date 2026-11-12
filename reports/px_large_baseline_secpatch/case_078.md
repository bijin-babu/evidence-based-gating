# case_078 · Deployment `jaeger`
*px_large_baseline_secpatch · proposed repair from px_large_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container jaeger: securityContext
- container jaeger: resources
- container jaeger: livenessProbe
- container jaeger: readinessProbe

**Skipped – proposed by the LLM but NOT applied (2):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.containers[0].image`

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -44,5 +44,11 @@
         - containerPort: 16686
           name: ui
-        resources: null
+        resources:
+          requests:
+            cpu: 100m
+            memory: 256Mi
+          limits:
+            cpu: 500m
+            memory: 512Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -52,10 +58,24 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 2103
+          runAsUser: 10001
           seccompProfile:
             type: RuntimeDefault
+        livenessProbe:
+          httpGet:
+            path: /jaeger/health
+            port: 14269
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        readinessProbe:
+          httpGet:
+            path: /jaeger/health
+            port: 14269
+          initialDelaySeconds: 30
+          periodSeconds: 10
       dnsPolicy: ClusterFirst
       securityContext:
         seccompProfile:
           type: RuntimeDefault
+        runAsUser: 10001
       serviceAccountName: jaeger
+      automountServiceAccountToken: false
```

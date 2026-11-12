# case_078 · Deployment `jaeger`
*px_large_chain_secpatch · proposed repair from px_large_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container jaeger: securityContext
- container jaeger: resources
- container jaeger: livenessProbe
- container jaeger: readinessProbe

**Skipped – proposed by the LLM but NOT applied (9):** review these by hand if they are needed

- `$.metadata.labels.app.kubernetes.io/part-of`
- `$.metadata.namespace`
- `$.spec.template.metadata.labels.app.kubernetes.io/name`
- `$.spec.template.metadata.labels.app.kubernetes.io/part-of`
- `$.spec.template.spec.containers[0].image`
- `$.spec.template.spec.hostIPC`
- `$.spec.template.spec.hostNetwork`
- `$.spec.template.spec.hostPID`
- `$.spec.template.spec.shareProcessNamespace`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 11 | 1 |
| kics | 12 | 4 |
| kubescape | 21 | 8 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seLinuxOptions` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seLinuxOptions` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -44,5 +44,11 @@
         - containerPort: 16686
           name: ui
-        resources: null
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -52,10 +58,28 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 2103
+          runAsUser: 10001
+          seLinuxOptions:
+            level: s0
           seccompProfile:
             type: RuntimeDefault
+        livenessProbe:
+          httpGet:
+            path: /health
+            port: 14269
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        readinessProbe:
+          httpGet:
+            path: /health
+            port: 14269
+          initialDelaySeconds: 30
+          periodSeconds: 10
       dnsPolicy: ClusterFirst
       securityContext:
+        runAsUser: 10001
+        seLinuxOptions:
+          level: s0
         seccompProfile:
           type: RuntimeDefault
       serviceAccountName: jaeger
+      automountServiceAccountToken: false
```

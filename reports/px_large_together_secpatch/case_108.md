# case_108 · StatefulSet `my-mimir-distributed-ingester-zone-c`
*px_large_together_secpatch · proposed repair from px_large_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod automountServiceAccountToken = false
- container ingester: securityContext
- container ingester: resources
- container ingester: livenessProbe
- container ingester: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (5):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.metadata.annotations.pod-security.kubernetes.io/audit`
- `$.spec.template.metadata.annotations.pod-security.kubernetes.io/enforce`
- `$.spec.template.metadata.annotations.pod-security.kubernetes.io/warn`
- `$.spec.template.metadata.namespace`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 8 | 1 |
| kics | 13 | 6 |
| kubescape | 15 | 7 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -91,5 +91,5 @@
       - name: ingester
         image: grafana/mimir:2.13.0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - -target=ingester
@@ -116,5 +116,10 @@
           containerPort: 7946
           protocol: TCP
-        livenessProbe: null
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: http-metrics
+          initialDelaySeconds: 30
+          periodSeconds: 10
         readinessProbe:
           httpGet:
@@ -123,4 +128,7 @@
           initialDelaySeconds: 60
         resources:
+          limits:
+            cpu: 500m
+            memory: 1Gi
           requests:
             cpu: 100m
@@ -132,5 +140,8 @@
             - ALL
           readOnlyRootFilesystem: true
+          seccompProfile:
+            type: RuntimeDefault
         env:
         - name: JAEGER_REPORTER_MAX_QUEUE_SIZE
           value: '1000'
+      automountServiceAccountToken: false
```

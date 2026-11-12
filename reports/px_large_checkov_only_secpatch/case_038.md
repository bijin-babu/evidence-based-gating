# case_038 · Deployment `my-lgtm-distributed-mimir-ruler`
*px_large_checkov_only_secpatch · proposed repair from px_large_checkov_only_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod automountServiceAccountToken = false
- container ruler: resources
- container ruler: livenessProbe
- container ruler: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (3):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.metadata.namespace`
- `$.spec.template.spec.containers[0].envFrom`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 8 | 1 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -50,5 +50,5 @@
       - name: ruler
         image: grafana/mimir:2.12.0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - -target=ruler
@@ -76,5 +76,10 @@
           containerPort: 7946
           protocol: TCP
-        livenessProbe: null
+        livenessProbe:
+          httpGet:
+            path: /ready
+            port: http-metrics
+          initialDelaySeconds: 45
+          periodSeconds: 10
         readinessProbe:
           httpGet:
@@ -83,4 +88,7 @@
           initialDelaySeconds: 45
         resources:
+          limits:
+            cpu: 100m
+            memory: 256Mi
           requests:
             cpu: 20m
@@ -120,2 +128,3 @@
       - name: active-queries
         emptyDir: {}
+      automountServiceAccountToken: false
```

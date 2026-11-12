# case_063 · Deployment `my-mimir-distributed-overrides-exporter`
*px_large_together_secpatch · proposed repair from px_large_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod automountServiceAccountToken = false
- container overrides-exporter: resources
- container overrides-exporter: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (2):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.metadata.namespace`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 7 | 1 |
| kics | 10 | 4 |
| kubescape | 15 | 7 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -48,5 +48,5 @@
       - name: overrides-exporter
         image: grafana/mimir:2.13.0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - -target=overrides-exporter
@@ -80,4 +80,7 @@
           initialDelaySeconds: 45
         resources:
+          limits:
+            cpu: 500m
+            memory: 256Mi
           requests:
             cpu: 100m
@@ -104,2 +107,3 @@
       - name: active-queries
         emptyDir: {}
+      automountServiceAccountToken: false
```

# case_148 · Deployment `my-lgtm-distributed-rollout-operator`
*px_large2_chain_secpatch · proposed repair from px_large2_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- container rollout-operator: securityContext
- container rollout-operator: resources
- container rollout-operator: livenessProbe
- container rollout-operator: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (4):** review these by hand if they are needed

- `$.metadata.annotations`
- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers[0].args[0]`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 7 | 1 |
| kics | 9 | 4 |
| kubescape | 14 | 7 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.cpu` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -42,6 +42,8 @@
             - ALL
           readOnlyRootFilesystem: true
+          seccompProfile:
+            type: RuntimeDefault
         image: grafana/rollout-operator:v0.13.0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - -kubernetes.namespace=default
@@ -58,6 +60,13 @@
         resources:
           limits:
+            cpu: 100m
             memory: 200Mi
           requests:
             cpu: 20m
             memory: 100Mi
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: http-metrics
+          initialDelaySeconds: 10
+          periodSeconds: 10
```

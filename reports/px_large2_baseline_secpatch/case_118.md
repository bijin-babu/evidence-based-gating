# case_118 · Deployment `collector`
*px_large2_baseline_secpatch · proposed repair from px_large2_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod automountServiceAccountToken = false
- container ot-collector: securityContext
- container ot-collector: resources

**Skipped – proposed by the LLM but NOT applied (2):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.containers[0].image`

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -64,5 +64,11 @@
             path: /
             port: 13133
-        resources: null
+        resources:
+          requests:
+            cpu: 100m
+            memory: 128Mi
+          limits:
+            cpu: 500m
+            memory: 256Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -72,5 +78,5 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 2103
+          runAsUser: 10001
           seccompProfile:
             type: RuntimeDefault
@@ -89,2 +95,3 @@
           name: collector-config
         name: collector-config-val
+      automountServiceAccountToken: false
```

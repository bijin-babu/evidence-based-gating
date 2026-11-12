# case_021 · Deployment `my-goldilocks-dashboard`
*px_large_chain_secpatch · proposed repair from px_large_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container goldilocks: resources
- annotation container.apparmor.security.beta.kubernetes.io/goldilocks

**Skipped – proposed by the LLM but NOT applied (4):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers[0].image`
- `$.spec.template.spec.networkPolicy`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 6 | 1 |
| kics | 10 | 4 |
| kubescape | 15 | 8 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.cpu` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.memory` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -24,7 +24,11 @@
         app.kubernetes.io/instance: my-goldilocks
         app.kubernetes.io/component: dashboard
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/goldilocks: runtime/default
     spec:
       serviceAccountName: my-goldilocks-dashboard
       securityContext:
+        runAsNonRoot: true
+        runAsUser: 10324
         seccompProfile:
           type: RuntimeDefault
@@ -59,5 +63,7 @@
             port: http
         resources:
-          limits: {}
+          limits:
+            cpu: 50m
+            memory: 512Mi
           requests:
             cpu: 25m
```

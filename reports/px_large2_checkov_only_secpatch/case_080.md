# case_080 · Deployment `my-sentry-snuba-transactions-consumer`
*px_large2_checkov_only_secpatch · proposed repair from px_large2_checkov_only_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false

**Skipped – proposed by the LLM but NOT applied (17):** review these by hand if they are needed

- `$.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod`
- `$.metadata.namespace`
- `$.spec.template.spec.containers[0].envFrom`
- `$.spec.template.spec.containers[0].image`
- `$.spec.template.spec.containers[0].imagePullPolicy`
- `$.spec.template.spec.containers[0].livenessProbe.exec`
- `$.spec.template.spec.containers[0].livenessProbe.httpGet`
- `$.spec.template.spec.containers[0].livenessProbe.initialDelaySeconds`
- `$.spec.template.spec.containers[0].livenessProbe.periodSeconds`
- `$.spec.template.spec.containers[0].name`
- `$.spec.template.spec.containers[0].ports`
- `$.spec.template.spec.containers[0].readinessProbe`
- `$.spec.template.spec.containers[0].resources.limits`
- `$.spec.template.spec.containers[0].resources.requests`
- `$.spec.template.spec.containers[0].securityContext`
- `$.spec.template.spec.containers[0].volumeMounts.length`
- `$.spec.template.spec.volumes.length`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 1 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -78,2 +78,8 @@
         configMap:
           name: my-sentry-snuba
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+      automountServiceAccountToken: false
```

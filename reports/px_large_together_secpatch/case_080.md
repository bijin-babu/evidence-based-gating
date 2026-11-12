# case_080 · ServiceAccount `my-lgtm-distributed-loki`
*px_large_together_secpatch · proposed repair from px_large_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- $.automountServiceAccountToken = false

**Skipped – proposed by the LLM but NOT applied (1):** review these by hand if they are needed

- `$.metadata.namespace`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 1 | 0 |
| kics | 2 | 1 |
| kubescape | 0 | 0 |

## What changed

| Path | Type |
|---|---|
| `$.automountServiceAccountToken` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -10,3 +10,3 @@
     app.kubernetes.io/version: 2.9.6
     app.kubernetes.io/managed-by: Helm
-automountServiceAccountToken: true
+automountServiceAccountToken: false
```

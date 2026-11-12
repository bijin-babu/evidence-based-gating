# case_054 · ServiceAccount `my-stacks-blockchain`
*px_large_chain_secpatch · proposed repair from px_large_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- $.automountServiceAccountToken = false

**Skipped – proposed by the LLM but NOT applied (2):** review these by hand if they are needed

- `$.metadata.labels.app.kubernetes.io/version`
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
@@ -11,3 +11,3 @@
     app.kubernetes.io/version: 2.5.0.0.5
     app.kubernetes.io/component: stacks-blockchain
-automountServiceAccountToken: true
+automountServiceAccountToken: false
```

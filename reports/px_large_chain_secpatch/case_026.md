# case_026 · Ingress `my-okteto-cluster-endpoint`
*px_large_chain_secpatch · proposed repair from px_large_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop converged_stable; file changed: False; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | deferred by v1 |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- nothing – no security change to take, original kept

**Skipped – proposed by the LLM but NOT applied (2):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.rules[0].http.paths[0].pathType`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 1 | 0 |
| kics | 1 | 1 |
| kubescape | 1 | 1 |

## Full change (original → proposed)

```diff
(no change)
```

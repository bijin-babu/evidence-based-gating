# case_043 · Ingress `my-harbor-ingress`
*px_large_together_secpatch · proposed repair from px_large_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop converged_stable; file changed: False; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | deferred by v1 |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- nothing – no security change to take, original kept

**Skipped – proposed by the LLM but NOT applied (4):** review these by hand if they are needed

- `$.metadata.annotations.ingress.kubernetes.io/proxy-body-size`
- `$.metadata.annotations.ingress.kubernetes.io/ssl-redirect`
- `$.metadata.namespace`
- `$.spec.tls[0].secretName`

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

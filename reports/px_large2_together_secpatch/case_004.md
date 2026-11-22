# case_004 · Ingress `my-apim3-gateway`
*px_large2_together_secpatch · proposed repair from px_large2_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: False; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | deferred by v1 |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- nothing – no security change to take, original kept

**Skipped – proposed by the LLM but NOT applied (4):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.rules[0].http.paths[0].backend.service.port.number`
- `$.spec.rules[0].http.paths[0].pathType`
- `$.spec.tls`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 1 | 0 |
| kics | 1 | 1 |
| kubescape | 2 | 1 |

## Full change (original → proposed)

```diff
(no change)
```

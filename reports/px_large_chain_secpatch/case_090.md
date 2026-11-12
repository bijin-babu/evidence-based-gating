# case_090 · Ingress `my-apim3-api-portal`
*px_large_chain_secpatch · proposed repair from px_large_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: False; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | deferred by v1 |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- nothing – no security change to take, original kept

**Skipped – proposed by the LLM but NOT applied (7):** review these by hand if they are needed

- `$.metadata.annotations.nginx.ingress.kubernetes.io/configuration-snippet`
- `$.metadata.annotations.nginx.ingress.kubernetes.io/force-ssl-redirect`
- `$.metadata.namespace`
- `$.spec.rules[0].http.paths[0].backend.service.port.number`
- `$.spec.rules[0].http.paths[0].pathType`
- `$.spec.tls`
- `$.status`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 2 | 0 |
| kics | 1 | 1 |
| kubescape | 2 | 1 |

## Full change (original → proposed)

```diff
(no change)
```

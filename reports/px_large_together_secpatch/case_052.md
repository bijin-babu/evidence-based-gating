# case_052 · Service `onepassword-connect`
*px_large_together_secpatch · proposed repair from px_large_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: False; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | deferred by v1 |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- nothing – no security change to take, original kept

**Skipped – proposed by the LLM but NOT applied (7):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.ports[0].targetPort`
- `$.spec.ports[1].targetPort`
- `$.spec.selector.app`
- `$.spec.selector.app.kubernetes.io/instance`
- `$.spec.selector.app.kubernetes.io/name`
- `$.spec.type`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 1 | 0 |
| kics | 4 | 2 |
| kubescape | 1 | 1 |

## Full change (original → proposed)

```diff
(no change)
```

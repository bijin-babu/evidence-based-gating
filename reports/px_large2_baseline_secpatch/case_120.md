# case_120 · Ingress `my-apim3-api-management`
*px_large2_baseline_secpatch · proposed repair from px_large2_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop completed; file changed: False; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | deferred by v1 |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- nothing – no security change to take, original kept

**Skipped – proposed by the LLM but NOT applied (2):** review these by hand if they are needed

- `$.metadata.annotations.nginx.ingress.kubernetes.io/configuration-snippet`
- `$.metadata.namespace`

## Full change (original → proposed)

```diff
(no change)
```

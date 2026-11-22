# case_087 · ServiceAccount `my-nacos-mysql`
*px_large2_chain_secpatch · proposed repair from px_large2_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- $.automountServiceAccountToken = false

**Skipped – proposed by the LLM but NOT applied (3):** review these by hand if they are needed

- `$.metadata.annotations`
- `$.metadata.namespace`
- `$.secrets`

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
@@ -11,5 +11,5 @@
     app.kubernetes.io/version: 8.0.32
   annotations: null
-automountServiceAccountToken: true
+automountServiceAccountToken: false
 secrets:
 - name: my-nacos-mysql
```

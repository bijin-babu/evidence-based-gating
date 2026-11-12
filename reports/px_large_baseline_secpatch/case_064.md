# case_064 · Pod `my-redpanda-test-kafka-nodelete`
*px_large_baseline_secpatch · proposed repair from px_large_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (11):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.containers[0].command[4]`
- `$.spec.containers[0].env`
- `$.spec.containers[0].image`
- `$.spec.containers[0].name`
- `$.spec.containers[0].resources`
- `$.spec.containers[0].securityContext`
- `$.spec.containers[0].volumeMounts`
- `$.spec.restartPolicy`
- `$.spec.securityContext`
- `$.spec.volumes`

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -13,4 +13,5 @@
     helm.sh/hook: test
     helm.sh/hook-delete-policy: before-hook-creation
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
 spec:
   restartPolicy: Never
```

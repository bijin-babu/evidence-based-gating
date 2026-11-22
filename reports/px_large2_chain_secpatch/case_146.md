# case_146 · Job `my-kyverno-migrate-resources`
*px_large2_chain_secpatch · proposed repair from px_large2_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 changed outside security settings: $.spec.template.metadata<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false

**Skipped – proposed by the LLM but NOT applied (9):** review these by hand if they are needed

- `$.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod`
- `$.metadata.namespace`
- `$.spec.template.spec.containers[0].image`
- `$.spec.template.spec.containers[0].imagePullPolicy`
- `$.spec.template.spec.containers[0].name`
- `$.spec.template.spec.containers[0].resources`
- `$.spec.template.spec.containers[0].securityContext.seLinuxOptions`
- `$.spec.template.spec.serviceAccount`
- `$.spec.template.spec.serviceAccountName`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 9 | 1 |
| kics | 11 | 3 |
| kubescape | 20 | 7 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -18,5 +18,5 @@
   backoffLimit: 2
   template:
-    metadata: null
+    metadata: {}
     spec:
       serviceAccount: my-kyverno-migrate-resources
@@ -62,2 +62,10 @@
           seccompProfile:
             type: RuntimeDefault
+      securityContext:
+        readOnlyRootFilesystem: true
+        runAsGroup: 65534
+        runAsNonRoot: true
+        runAsUser: 65534
+        seLinuxOptions:
+          level: s0
+      automountServiceAccountToken: false
```

# case_065 · Deployment `my-apim3-portal`
*px_large2_chain_secpatch · proposed repair from px_large2_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container my-apim3-portal: securityContext

**Skipped – proposed by the LLM but NOT applied (3):** review these by hand if they are needed

- `$.metadata.annotations`
- `$.metadata.namespace`
- `$.spec.template.spec.containers[0].image`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 11 | 1 |
| kics | 12 | 4 |
| kubescape | 13 | 6 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -32,5 +32,10 @@
         app.kubernetes.io/component: portal
     spec:
-      securityContext: null
+      securityContext:
+        runAsUser: 10001
+        seLinuxOptions:
+          level: sandbox
+        seccompProfile:
+          type: RuntimeDefault
       affinity: {}
       nodeSelector: {}
@@ -43,7 +48,12 @@
         imagePullPolicy: Always
         securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
           runAsGroup: 101
           runAsNonRoot: true
-          runAsUser: 101
+          runAsUser: 10001
         env:
         - name: PORTAL_API_URL
@@ -91,2 +101,3 @@
         configMap:
           name: my-apim3-portal
+      automountServiceAccountToken: false
```

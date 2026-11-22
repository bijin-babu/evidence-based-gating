# case_065 · Deployment `my-apim3-portal`
*px_large2_together_secpatch · proposed repair from px_large2_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container my-apim3-portal: securityContext
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (2):** review these by hand if they are needed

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
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -26,4 +26,5 @@
         chaos.alpha.kubernetes.io/enabled: 'false'
         checksum/config: fb00b735a2f525a1d70ea649d43fc3d41b5533cd963975c353059339dc1bdb13
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app.kubernetes.io/name: apim3
@@ -32,5 +33,8 @@
         app.kubernetes.io/component: portal
     spec:
-      securityContext: null
+      securityContext:
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       affinity: {}
       nodeSelector: {}
@@ -43,7 +47,12 @@
         imagePullPolicy: Always
         securityContext:
-          runAsGroup: 101
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsGroup: 10000
           runAsNonRoot: true
-          runAsUser: 101
+          runAsUser: 10000
         env:
         - name: PORTAL_API_URL
@@ -91,2 +100,3 @@
         configMap:
           name: my-apim3-portal
+      automountServiceAccountToken: false
```

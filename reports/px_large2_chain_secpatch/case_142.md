# case_142 · Deployment `my-apim3-api`
*px_large2_chain_secpatch · proposed repair from px_large2_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container my-apim3-api: securityContext
- annotation container.apparmor.security.beta.kubernetes.io/my-apim3-api

**Skipped – proposed by the LLM but NOT applied (4):** review these by hand if they are needed

- `$.metadata.annotations`
- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers[0].image`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 11 | 1 |
| kics | 12 | 3 |
| kubescape | 15 | 8 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations.container.apparmor.security.beta.kubernetes.io/my-apim3-api` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -26,4 +26,5 @@
         chaos.alpha.kubernetes.io/enabled: 'false'
         checksum/config: 3697c52fb2dee44eb2d6c1ff4e4bd61b978a386b684009dc12d936ed4d2f97e5
+        container.apparmor.security.beta.kubernetes.io/my-apim3-api: runtime/default
       labels:
         app.kubernetes.io/name: apim3
@@ -32,5 +33,11 @@
         app.kubernetes.io/component: api
     spec:
-      securityContext: null
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 1000
+        seLinuxOptions:
+          level: s0
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccountName: my-apim3-apim3
       affinity: {}
@@ -45,6 +52,11 @@
         imagePullPolicy: Always
         securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10001
         ports:
         - name: http
```

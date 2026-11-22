# case_024 · Deployment `my-cert-manager-webhook`
*px_large2_together_secpatch · proposed repair from px_large2_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container cert-manager-webhook: securityContext
- container cert-manager-webhook: resources
- container cert-manager-webhook: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (2):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 10 | 1 |
| kics | 13 | 4 |
| kubescape | 16 | 7 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seLinuxOptions` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -34,4 +34,6 @@
       securityContext:
         runAsNonRoot: true
+        seLinuxOptions:
+          level: sandbox
         seccompProfile:
           type: RuntimeDefault
@@ -39,5 +41,5 @@
       - name: cert-manager-webhook
         image: quay.io/jetstack/cert-manager-webhook:v1.15.3
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - --v=2
@@ -81,4 +83,5 @@
             - ALL
           readOnlyRootFilesystem: true
+          runAsUser: 10001
         env:
         - name: POD_NAMESPACE
@@ -86,4 +89,11 @@
             fieldRef:
               fieldPath: metadata.namespace
+        resources:
+          limits:
+            cpu: 500m
+            memory: 256Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
       nodeSelector:
         kubernetes.io/os: linux
```

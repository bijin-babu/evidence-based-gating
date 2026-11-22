# case_024 · Deployment `my-cert-manager-webhook`
*px_large2_chain_secpatch · proposed repair from px_large2_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- container cert-manager-webhook: securityContext
- container cert-manager-webhook: resources
- container cert-manager-webhook: imagePullPolicy
- annotation container.apparmor.security.beta.kubernetes.io/cert-manager-webhook

**Skipped – proposed by the LLM but NOT applied (4):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.networkPolicy`
- `$.spec.template.spec.tolerations`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 10 | 1 |
| kics | 13 | 3 |
| kubescape | 16 | 7 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -29,4 +29,6 @@
         app.kubernetes.io/managed-by: Helm
         helm.sh/chart: cert-manager-v1.15.3
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/cert-manager-webhook: runtime/default
     spec:
       serviceAccountName: my-cert-manager-webhook
@@ -39,5 +41,5 @@
       - name: cert-manager-webhook
         image: quay.io/jetstack/cert-manager-webhook:v1.15.3
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - --v=2
@@ -81,4 +83,6 @@
             - ALL
           readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
         env:
         - name: POD_NAMESPACE
@@ -86,4 +90,11 @@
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

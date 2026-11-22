# case_024 · Deployment `my-cert-manager-webhook`
*px_large2_baseline_secpatch · proposed repair from px_large2_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- container cert-manager-webhook: securityContext
- container cert-manager-webhook: resources
- container cert-manager-webhook: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (2):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -39,5 +39,5 @@
       - name: cert-manager-webhook
         image: quay.io/jetstack/cert-manager-webhook:v1.15.3
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - --v=2
@@ -81,4 +81,5 @@
             - ALL
           readOnlyRootFilesystem: true
+          runAsUser: 10001
         env:
         - name: POD_NAMESPACE
@@ -86,4 +87,11 @@
             fieldRef:
               fieldPath: metadata.namespace
+        resources:
+          requests:
+            memory: 256Mi
+            cpu: 100m
+          limits:
+            memory: 512Mi
+            cpu: 500m
       nodeSelector:
         kubernetes.io/os: linux
```

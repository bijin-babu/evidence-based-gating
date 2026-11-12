# case_132 · Job `my-kyverno-scale-to-zero`
*px_large_together_secpatch · proposed repair from px_large_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 changed outside security settings: $.spec.template.metadata |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container kubectl: resources
- container kubectl: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (4):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.annotations`
- `$.spec.template.spec.serviceAccount`
- `$.spec.template.spec.serviceAccountName`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 9 | 1 |
| kics | 11 | 4 |
| kubescape | 20 | 9 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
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
       serviceAccount: kyverno-admission-controller
@@ -25,5 +25,5 @@
       - name: kubectl
         image: bitnami/kubectl:1.28.5
-        imagePullPolicy: null
+        imagePullPolicy: Always
         command:
         - /bin/bash
@@ -51,2 +51,14 @@
           seccompProfile:
             type: RuntimeDefault
+        resources:
+          limits:
+            cpu: 500m
+            memory: 256Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
+      securityContext:
+        runAsGroup: 65534
+        runAsNonRoot: true
+        runAsUser: 65534
+      automountServiceAccountToken: false
```

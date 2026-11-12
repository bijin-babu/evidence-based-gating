# case_031 · Job `my-cockroachdb-self-signer-cleaner`
*px_large_together_secpatch · proposed repair from px_large_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container cleaner: securityContext
- container cleaner: resources
- container cleaner: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (4):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.metadata.name`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers[0].args[1]`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 11 | 1 |
| kics | 14 | 4 |
| kubescape | 20 | 9 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -24,15 +24,15 @@
     spec:
       securityContext:
+        fsGroup: 1000
+        runAsGroup: 1000
+        runAsNonRoot: true
+        runAsUser: 10001
         seccompProfile:
           type: RuntimeDefault
-        runAsGroup: 1000
-        runAsUser: 1000
-        fsGroup: 1000
-        runAsNonRoot: true
       restartPolicy: Never
       containers:
       - name: cleaner
         image: gcr.io/cockroachlabs-helm-charts/cockroach-self-signer-cert:1.5
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - cleanup
@@ -46,3 +46,11 @@
             drop:
             - ALL
+          readOnlyRootFilesystem: true
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
       serviceAccountName: my-cockroachdb-rotate-self-signer
```

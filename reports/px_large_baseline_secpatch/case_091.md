# case_091 · CronJob `my-okteto-gc`
*px_large_baseline_secpatch · proposed repair from px_large_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container gc: securityContext
- container gc: resources
- container gc: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (3):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.jobTemplate.spec.template.spec.automountServiceAccountToken`
- `$.spec.jobTemplate.spec.template.spec.containers[0].envFrom.length`

## What changed

| Path | Type |
|---|---|
| `$.spec.jobTemplate.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.jobTemplate.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -47,5 +47,5 @@
           - name: gc
             image: okteto/backend:143246320
-            imagePullPolicy: IfNotPresent
+            imagePullPolicy: Always
             args:
             - gc
@@ -67,3 +67,21 @@
               mountPath: /run/secrets/tls
               readOnly: true
+            securityContext:
+              runAsNonRoot: true
+              runAsUser: 1000
+              capabilities:
+                drop:
+                - ALL
+              readOnlyRootFilesystem: true
+              allowPrivilegeEscalation: false
+            resources:
+              requests:
+                cpu: 100m
+                memory: 128Mi
+              limits:
+                cpu: 500m
+                memory: 256Mi
           priorityClassName: null
+          securityContext:
+            runAsUser: 10000
+            runAsNonRoot: true
```

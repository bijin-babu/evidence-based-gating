# case_091 · CronJob `my-okteto-gc`
*px_large_together_secpatch · proposed repair from px_large_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container gc: securityContext
- container gc: resources
- container gc: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (8):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.jobTemplate.spec.automountServiceAccountToken`
- `$.spec.jobTemplate.spec.template.spec.containers[0].env[0].value`
- `$.spec.jobTemplate.spec.template.spec.containers[0].env[0].valueFrom`
- `$.spec.jobTemplate.spec.template.spec.containers[0].env[1].value`
- `$.spec.jobTemplate.spec.template.spec.containers[0].env[1].valueFrom`
- `$.spec.jobTemplate.spec.template.spec.containers[0].volumeMounts.length`
- `$.spec.jobTemplate.spec.template.spec.volumes.length`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 2 |
| kics | 20 | 6 |
| kubescape | 25 | 13 |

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
@@ -67,3 +67,23 @@
               mountPath: /run/secrets/tls
               readOnly: true
+            securityContext:
+              allowPrivilegeEscalation: false
+              capabilities:
+                drop:
+                - ALL
+              readOnlyRootFilesystem: true
+              runAsNonRoot: true
+              runAsUser: 10000
+            resources:
+              limits:
+                cpu: 500m
+                memory: 512Mi
+              requests:
+                cpu: 200m
+                memory: 256Mi
           priorityClassName: null
+          securityContext:
+            runAsNonRoot: true
+            runAsUser: 10000
+            seccompProfile:
+              type: RuntimeDefault
```

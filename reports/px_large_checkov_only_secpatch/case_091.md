# case_091 · CronJob `my-okteto-gc`
*px_large_checkov_only_secpatch · proposed repair from px_large_checkov_only_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_clean; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container gc: securityContext
- container gc: resources
- container gc: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (6):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.jobTemplate.spec.template.spec.automountServiceAccountToken`
- `$.spec.jobTemplate.spec.template.spec.containers[0].envFrom.length`
- `$.spec.jobTemplate.spec.template.spec.volumes.length`
- `$.spec.schedule`
- `$.spec.startingDeadlineSeconds`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 0 |

## What changed

| Path | Type |
|---|---|
| `$.spec.jobTemplate.spec.template.metadata.annotations` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.jobTemplate.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -26,4 +26,6 @@
             app.kubernetes.io/component: gc
             app.kubernetes.io/part-of: okteto
+          annotations:
+            seccomp.security.alpha.kubernetes.io/pod: docker/default
         spec:
           affinity:
@@ -47,5 +49,5 @@
           - name: gc
             image: okteto/backend:143246320
-            imagePullPolicy: IfNotPresent
+            imagePullPolicy: Always
             args:
             - gc
@@ -67,3 +69,22 @@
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
+                memory: 256Mi
+              requests:
+                cpu: 100m
+                memory: 128Mi
           priorityClassName: null
+          securityContext:
+            runAsUser: 10000
+            runAsNonRoot: true
+            runAsGroup: 3000
```

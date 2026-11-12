# case_091 · CronJob `my-okteto-gc`
*px_large_chain_secpatch · proposed repair from px_large_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container gc: securityContext
- container gc: resources
- container gc: livenessProbe
- container gc: readinessProbe
- container gc: imagePullPolicy
- annotation container.apparmor.security.beta.kubernetes.io/gc
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (9):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.jobTemplate.spec.automountServiceAccountToken`
- `$.spec.jobTemplate.spec.template.spec.containers[0].env[0].value`
- `$.spec.jobTemplate.spec.template.spec.containers[0].env[0].valueFrom`
- `$.spec.jobTemplate.spec.template.spec.containers[0].env[1].value`
- `$.spec.jobTemplate.spec.template.spec.containers[0].env[1].valueFrom`
- `$.spec.jobTemplate.spec.template.spec.containers[0].envFrom.length`
- `$.spec.jobTemplate.spec.template.spec.containers[0].volumeMounts.length`
- `$.spec.jobTemplate.spec.template.spec.volumes.length`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 1 |
| kics | 20 | 4 |
| kubescape | 25 | 10 |

## What changed

| Path | Type |
|---|---|
| `$.spec.jobTemplate.spec.template.metadata.annotations` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.jobTemplate.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -26,4 +26,7 @@
             app.kubernetes.io/component: gc
             app.kubernetes.io/part-of: okteto
+          annotations:
+            container.apparmor.security.beta.kubernetes.io/gc: runtime/default
+            seccomp.security.alpha.kubernetes.io/pod: runtime/default
         spec:
           affinity:
@@ -47,5 +50,5 @@
           - name: gc
             image: okteto/backend:143246320
-            imagePullPolicy: IfNotPresent
+            imagePullPolicy: Always
             args:
             - gc
@@ -67,3 +70,34 @@
               mountPath: /run/secrets/tls
               readOnly: true
+            securityContext:
+              allowPrivilegeEscalation: false
+              capabilities:
+                drop:
+                - ALL
+              readOnlyRootFilesystem: true
+            resources:
+              limits:
+                cpu: 200m
+                memory: 256Mi
+              requests:
+                cpu: 100m
+                memory: 128Mi
+            livenessProbe:
+              httpGet:
+                path: /healthz
+                port: 8080
+              initialDelaySeconds: 3
+              periodSeconds: 3
+            readinessProbe:
+              httpGet:
+                path: /ready
+                port: 8080
+              initialDelaySeconds: 3
+              periodSeconds: 3
           priorityClassName: null
+          securityContext:
+            apparmorProfile: runtime/default
+            runAsNonRoot: true
+            runAsUser: 10001
+            seccompProfile:
+              type: RuntimeDefault
```

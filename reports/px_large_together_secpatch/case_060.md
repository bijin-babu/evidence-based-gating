# case_060 · CronJob `kyverno-cleanup-cluster-ephemeral-reports`
*px_large_together_secpatch · proposed repair from px_large_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 changed outside security settings: $.spec.jobTemplate.spec.template.metadata |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container cleanup: securityContext
- container cleanup: resources
- container cleanup: livenessProbe
- container cleanup: readinessProbe
- container cleanup: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod
- annotation container.apparmor.security.beta.kubernetes.io/cleanup

**Skipped – proposed by the LLM but NOT applied (3):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.jobTemplate.spec.template.spec.automountServiceAccountToken`
- `$.spec.startingDeadlineSeconds`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 11 | 0 |
| kics | 13 | 3 |
| kubescape | 21 | 9 |

## What changed

| Path | Type |
|---|---|
| `$.spec.jobTemplate.spec.template.metadata` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.jobTemplate.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.jobTemplate.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -20,5 +20,8 @@
       backoffLimit: 3
       template:
-        metadata: null
+        metadata:
+          annotations:
+            seccomp.security.alpha.kubernetes.io/pod: runtime/default
+            container.apparmor.security.beta.kubernetes.io/cleanup: runtime/default
         spec:
           serviceAccountName: kyverno-cleanup-jobs
@@ -26,5 +29,5 @@
           - name: cleanup
             image: bitnami/kubectl:1.28.5
-            imagePullPolicy: null
+            imagePullPolicy: Always
             command:
             - /bin/bash
@@ -43,5 +46,31 @@
               readOnlyRootFilesystem: true
               runAsNonRoot: true
+              runAsUser: 10001
               seccompProfile:
                 type: RuntimeDefault
+            resources:
+              limits:
+                cpu: 200m
+                memory: 256Mi
+              requests:
+                cpu: 100m
+                memory: 128Mi
+            livenessProbe:
+              exec:
+                command:
+                - cat
+                - /tmp/healthy
+              initialDelaySeconds: 15
+              periodSeconds: 20
+            readinessProbe:
+              exec:
+                command:
+                - cat
+                - /tmp/healthy
+              initialDelaySeconds: 5
+              periodSeconds: 10
           restartPolicy: OnFailure
+          securityContext:
+            runAsUser: 10001
+            seccompProfile:
+              type: RuntimeDefault
```

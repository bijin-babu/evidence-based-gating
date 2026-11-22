# case_090 · CronJob `my-matomo-archive`
*px_large2_checkov_only_secpatch · proposed repair from px_large2_checkov_only_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_clean; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod automountServiceAccountToken = false
- container my-matomo-archive: securityContext
- container my-matomo-archive: resources
- container my-matomo-archive: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (6):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.jobTemplate.spec.template.spec.containers[0].env[5].name`
- `$.spec.jobTemplate.spec.template.spec.containers[0].env[5].value`
- `$.spec.jobTemplate.spec.template.spec.containers[0].env[5].valueFrom`
- `$.spec.jobTemplate.spec.template.spec.containers[0].volumeMounts.length`
- `$.spec.jobTemplate.spec.template.spec.volumes.length`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 10 | 0 |

## What changed

| Path | Type |
|---|---|
| `$.spec.jobTemplate.spec.template.metadata.annotations` | security setting |
| `$.spec.jobTemplate.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].securityContext.runAsGroup` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -25,6 +25,8 @@
             app.kubernetes.io/version: 5.1.1
             app.kubernetes.io/component: archive
+          annotations:
+            seccomp.security.alpha.kubernetes.io/pod: runtime/default
         spec:
-          automountServiceAccountToken: true
+          automountServiceAccountToken: false
           restartPolicy: OnFailure
           initContainers: null
@@ -37,5 +39,5 @@
           - name: my-matomo-archive
             image: docker.io/bitnami/matomo:5.1.1-debian-12-r1
-            imagePullPolicy: IfNotPresent
+            imagePullPolicy: Always
             securityContext:
               allowPrivilegeEscalation: false
@@ -44,8 +46,8 @@
                 - ALL
               privileged: false
-              readOnlyRootFilesystem: false
-              runAsGroup: 0
+              readOnlyRootFilesystem: true
+              runAsGroup: 1001
               runAsNonRoot: true
-              runAsUser: 1001
+              runAsUser: 10001
               seLinuxOptions: {}
               seccompProfile:
@@ -79,5 +81,8 @@
             - name: matomo-data
               mountPath: /bitnami/matomo
-            resources: {}
+            resources:
+              limits:
+                cpu: 500m
+                memory: 512Mi
           volumes:
           - name: matomo-data
```

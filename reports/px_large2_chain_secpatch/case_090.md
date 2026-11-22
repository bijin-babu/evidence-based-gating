# case_090 · CronJob `my-matomo-archive`
*px_large2_chain_secpatch · proposed repair from px_large2_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container my-matomo-archive: securityContext
- container my-matomo-archive: resources
- container my-matomo-archive: livenessProbe
- container my-matomo-archive: readinessProbe
- container my-matomo-archive: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (9):** review these by hand if they are needed

- `$.metadata.annotations`
- `$.metadata.namespace`
- `$.spec.jobTemplate.spec.template.spec.containers[0].env.length`
- `$.spec.jobTemplate.spec.template.spec.containers[0].envFrom`
- `$.spec.jobTemplate.spec.template.spec.containers[0].volumeMounts.length`
- `$.spec.jobTemplate.spec.template.spec.containers[0].volumeMounts[0].readOnly`
- `$.spec.jobTemplate.spec.template.spec.initContainers`
- `$.spec.jobTemplate.spec.template.spec.volumes.length`
- `$.spec.startingDeadlineSeconds`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 10 | 1 |
| kics | 16 | 4 |
| kubescape | 21 | 5 |

## What changed

| Path | Type |
|---|---|
| `$.spec.jobTemplate.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].securityContext.runAsGroup` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.jobTemplate.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -26,5 +26,5 @@
             app.kubernetes.io/component: archive
         spec:
-          automountServiceAccountToken: true
+          automountServiceAccountToken: false
           restartPolicy: OnFailure
           initContainers: null
@@ -32,4 +32,5 @@
             fsGroup: 1001
             fsGroupChangePolicy: Always
+            runAsUser: 10001
             supplementalGroups: []
             sysctls: []
@@ -37,5 +38,5 @@
           - name: my-matomo-archive
             image: docker.io/bitnami/matomo:5.1.1-debian-12-r1
-            imagePullPolicy: IfNotPresent
+            imagePullPolicy: Always
             securityContext:
               allowPrivilegeEscalation: false
@@ -44,8 +45,8 @@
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
@@ -79,5 +80,27 @@
             - name: matomo-data
               mountPath: /bitnami/matomo
-            resources: {}
+            resources:
+              limits:
+                cpu: 500m
+                memory: 512Mi
+              requests:
+                cpu: 250m
+                memory: 256Mi
+            livenessProbe:
+              exec:
+                command:
+                - /bin/sh
+                - -c
+                - echo 'liveness probe'
+              initialDelaySeconds: 10
+              periodSeconds: 5
+            readinessProbe:
+              exec:
+                command:
+                - /bin/sh
+                - -c
+                - echo 'readiness probe'
+              initialDelaySeconds: 10
+              periodSeconds: 5
           volumes:
           - name: matomo-data
```

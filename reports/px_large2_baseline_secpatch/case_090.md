# case_090 · CronJob `my-matomo-archive`
*px_large2_baseline_secpatch · proposed repair from px_large2_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod automountServiceAccountToken = false
- container my-matomo-archive: securityContext
- container my-matomo-archive: resources
- container my-matomo-archive: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (3):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.jobTemplate.spec.template.spec.containers[0].envFrom`
- `$.spec.jobTemplate.spec.template.spec.initContainers`

## What changed

| Path | Type |
|---|---|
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
@@ -26,5 +26,5 @@
             app.kubernetes.io/component: archive
         spec:
-          automountServiceAccountToken: true
+          automountServiceAccountToken: false
           restartPolicy: OnFailure
           initContainers: null
@@ -37,5 +37,5 @@
           - name: my-matomo-archive
             image: docker.io/bitnami/matomo:5.1.1-debian-12-r1
-            imagePullPolicy: IfNotPresent
+            imagePullPolicy: Always
             securityContext:
               allowPrivilegeEscalation: false
@@ -44,8 +44,8 @@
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
@@ -79,5 +79,8 @@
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

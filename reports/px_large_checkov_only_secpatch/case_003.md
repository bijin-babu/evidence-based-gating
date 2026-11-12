# case_003 · StatefulSet `my-discourse-redis-master`
*px_large_checkov_only_secpatch · proposed repair from px_large_checkov_only_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container redis: securityContext
- container redis: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (10):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.containers[0].env[3].name`
- `$.spec.template.spec.containers[0].env[3].value`
- `$.spec.template.spec.containers[0].env[3].valueFrom`
- `$.spec.template.spec.containers[0].env[4].name`
- `$.spec.template.spec.containers[0].env[4].value`
- `$.spec.template.spec.containers[0].env[5].name`
- `$.spec.template.spec.containers[0].env[5].value`
- `$.spec.template.spec.containers[0].volumeMounts.length`
- `$.spec.template.spec.volumes.length`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 6 | 1 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.fsGroup` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -38,5 +38,5 @@
     spec:
       securityContext:
-        fsGroup: 1001
+        fsGroup: 10001
         fsGroupChangePolicy: Always
         supplementalGroups: []
@@ -62,5 +62,5 @@
       - name: redis
         image: docker.io/bitnami/redis:7.4.0-debian-12-r4
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
           allowPrivilegeEscalation: false
@@ -69,7 +69,7 @@
             - ALL
           readOnlyRootFilesystem: true
-          runAsGroup: 1001
+          runAsGroup: 10001
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10001
           seLinuxOptions: {}
           seccompProfile:
```

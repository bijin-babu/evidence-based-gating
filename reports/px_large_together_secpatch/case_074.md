# case_074 · StatefulSet `my-mongodb-sharded-shard0-data`
*px_large_together_secpatch · proposed repair from px_large_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- container mongodb: securityContext
- container mongodb: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (10):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.containers[0].env.length`
- `$.spec.template.spec.containers[0].env[15].name`
- `$.spec.template.spec.containers[0].env[15].value`
- `$.spec.template.spec.containers[0].env[15].valueFrom`
- `$.spec.template.spec.containers[0].env[16].name`
- `$.spec.template.spec.containers[0].env[16].value`
- `$.spec.template.spec.containers[0].env[16].valueFrom`
- `$.spec.template.spec.containers[0].volumeMounts.length`
- `$.spec.template.spec.volumes.length`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 6 | 1 |
| kics | 11 | 6 |
| kubescape | 8 | 6 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seLinuxOptions.level` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -57,5 +57,5 @@
       - name: mongodb
         image: docker.io/bitnami/mongodb-sharded:7.0.14-debian-12-r0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
           allowPrivilegeEscalation: false
@@ -67,6 +67,7 @@
           runAsGroup: 1001
           runAsNonRoot: true
-          runAsUser: 1001
-          seLinuxOptions: {}
+          runAsUser: 10001
+          seLinuxOptions:
+            level: s0
           seccompProfile:
             type: RuntimeDefault
```

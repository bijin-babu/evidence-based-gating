# case_020 · StatefulSet `my-cassandra`
*px_large_chain_secpatch · proposed repair from px_large_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- container cassandra: securityContext
- container cassandra: livenessProbe
- container cassandra: readinessProbe

**Skipped – proposed by the LLM but NOT applied (37):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.containers[0].env.length`
- `$.spec.template.spec.containers[0].env[2].value`
- `$.spec.template.spec.containers[0].env[3].name`
- `$.spec.template.spec.containers[0].env[3].value`
- `$.spec.template.spec.containers[0].env[3].valueFrom`
- `$.spec.template.spec.containers[0].env[4].name`
- `$.spec.template.spec.containers[0].env[4].value`
- `$.spec.template.spec.containers[0].env[4].valueFrom`
- `$.spec.template.spec.containers[0].env[5].name`
- `$.spec.template.spec.containers[0].env[5].value`
- `$.spec.template.spec.containers[0].env[5].valueFrom`
- `$.spec.template.spec.containers[0].env[6].name`
- `$.spec.template.spec.containers[0].env[6].value`
- `$.spec.template.spec.containers[0].env[7].name`
- `$.spec.template.spec.containers[0].env[7].value`
- `$.spec.template.spec.containers[0].env[8].name`
- `$.spec.template.spec.containers[0].env[8].value`
- `$.spec.template.spec.containers[0].env[9].name`
- `$.spec.template.spec.containers[0].env[9].value`
- `$.spec.template.spec.containers[0].env[10].name`
- `$.spec.template.spec.containers[0].env[10].value`
- `$.spec.template.spec.containers[0].env[11].name`
- `$.spec.template.spec.containers[0].env[11].value`
- `$.spec.template.spec.containers[0].env[12].name`
- `$.spec.template.spec.containers[0].env[12].value`
- `$.spec.template.spec.containers[0].env[13].name`
- `$.spec.template.spec.containers[0].env[13].value`
- `$.spec.template.spec.containers[0].env[14].name`
- `$.spec.template.spec.containers[0].env[14].value`
- `$.spec.template.spec.containers[0].env[15].name`
- `$.spec.template.spec.containers[0].env[15].value`
- `$.spec.template.spec.containers[0].env[15].valueFrom`
- `$.spec.template.spec.containers[0].env[16].name`
- `$.spec.template.spec.containers[0].env[16].value`
- `$.spec.template.spec.containers[0].env[16].valueFrom`
- `$.spec.template.spec.containers[0].image`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 6 | 1 |
| kics | 11 | 6 |
| kubescape | 10 | 8 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].livenessProbe.exec.command[2]` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.exec.command[2]` | security setting |
| `$.spec.template.spec.containers[0].securityContext.annotations` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seLinuxOptions.level` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -61,4 +61,6 @@
         imagePullPolicy: IfNotPresent
         securityContext:
+          annotations:
+            container.apparmor.security.beta.kubernetes.io/cassandra: runtime/default
           allowPrivilegeEscalation: false
           capabilities:
@@ -69,6 +71,7 @@
           runAsGroup: 1001
           runAsNonRoot: true
-          runAsUser: 1001
-          seLinuxOptions: {}
+          runAsUser: 10001
+          seLinuxOptions:
+            level: sandbox
           seccompProfile:
             type: RuntimeDefault
@@ -123,12 +126,10 @@
             - /bin/bash
             - -ec
-            - 'nodetool info | grep "Native Transport active: true"
-
-              '
+            - 'nodetool info | grep "Native Transport active: true"'
+          failureThreshold: 5
           initialDelaySeconds: 60
           periodSeconds: 30
+          successThreshold: 1
           timeoutSeconds: 30
-          successThreshold: 1
-          failureThreshold: 5
         readinessProbe:
           exec:
@@ -136,12 +137,10 @@
             - /bin/bash
             - -ec
-            - 'nodetool status | grep -E "^UN\\s+${POD_IP}"
-
-              '
+            - nodetool status | grep -E "^UN\\s+${POD_IP}"
+          failureThreshold: 5
           initialDelaySeconds: 60
           periodSeconds: 10
+          successThreshold: 1
           timeoutSeconds: 30
-          successThreshold: 1
-          failureThreshold: 5
         lifecycle:
           preStop:
```

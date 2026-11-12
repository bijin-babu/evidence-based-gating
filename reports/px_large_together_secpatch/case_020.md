# case_020 · StatefulSet `my-cassandra`
*px_large_together_secpatch · proposed repair from px_large_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- container cassandra: securityContext
- container cassandra: livenessProbe
- container cassandra: readinessProbe
- container cassandra: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (35):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.containers[0].env.length`
- `$.spec.template.spec.containers[0].env[2].value`
- `$.spec.template.spec.containers[0].env[3].name`
- `$.spec.template.spec.containers[0].env[3].valueFrom.fieldRef`
- `$.spec.template.spec.containers[0].env[3].valueFrom.secretKeyRef`
- `$.spec.template.spec.containers[0].env[4].name`
- `$.spec.template.spec.containers[0].env[4].valueFrom.fieldRef.fieldPath`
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
- `$.spec.template.spec.containers[0].env[16].name`
- `$.spec.template.spec.containers[0].env[16].value`
- `$.spec.template.spec.containers[0].volumeMounts.length`
- `$.spec.template.spec.volumes.length`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 6 | 1 |
| kics | 11 | 6 |
| kubescape | 10 | 8 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe.exec.command[2]` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.exec.command[2]` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -59,5 +59,5 @@
           \ /opt/bitnami/scripts/cassandra/run.sh\n"
         image: docker.io/bitnami/cassandra:5.0.0-debian-12-r4
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
           allowPrivilegeEscalation: false
@@ -69,5 +69,5 @@
           runAsGroup: 1001
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10001
           seLinuxOptions: {}
           seccompProfile:
@@ -123,12 +123,10 @@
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
@@ -136,12 +134,10 @@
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

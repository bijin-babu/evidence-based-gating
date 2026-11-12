# case_127 · StatefulSet `my-gitea-postgresql-ha-postgresql`
*px_large_checkov_only_secpatch · proposed repair from px_large_checkov_only_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- container postgresql: securityContext
- container postgresql: readinessProbe
- container postgresql: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (69):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.containers[0].env.length`
- `$.spec.template.spec.containers[0].env[3].name`
- `$.spec.template.spec.containers[0].env[3].value`
- `$.spec.template.spec.containers[0].env[3].valueFrom`
- `$.spec.template.spec.containers[0].env[4].name`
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
- `$.spec.template.spec.containers[0].env[15].name`
- `$.spec.template.spec.containers[0].env[15].value`
- `$.spec.template.spec.containers[0].env[15].valueFrom`
- `$.spec.template.spec.containers[0].env[16].name`
- `$.spec.template.spec.containers[0].env[16].value`
- `$.spec.template.spec.containers[0].env[17].name`
- `$.spec.template.spec.containers[0].env[17].value`
- `$.spec.template.spec.containers[0].env[17].valueFrom`
- `$.spec.template.spec.containers[0].env[18].name`
- `$.spec.template.spec.containers[0].env[18].value`
- `$.spec.template.spec.containers[0].env[19].name`
- `$.spec.template.spec.containers[0].env[19].value`
- `$.spec.template.spec.containers[0].env[19].valueFrom`
- `$.spec.template.spec.containers[0].env[20].name`
- `$.spec.template.spec.containers[0].env[20].value`
- `$.spec.template.spec.containers[0].env[21].name`
- `$.spec.template.spec.containers[0].env[21].value`
- `$.spec.template.spec.containers[0].env[21].valueFrom`
- `$.spec.template.spec.containers[0].env[22].name`
- `$.spec.template.spec.containers[0].env[22].value`
- `$.spec.template.spec.containers[0].env[23].name`
- `$.spec.template.spec.containers[0].env[23].value`
- `$.spec.template.spec.containers[0].env[24].name`
- `$.spec.template.spec.containers[0].env[24].value`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 6 | 1 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.exec.command[2]` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -60,5 +60,5 @@
       - name: postgresql
         image: docker.io/bitnami/postgresql-repmgr:16.3.0-debian-12-r20
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
           allowPrivilegeEscalation: false
@@ -70,5 +70,5 @@
           runAsGroup: 1001
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10001
           seccompProfile:
             type: RuntimeDefault
@@ -187,4 +187,10 @@
               -p 5432 -c "SELECT 1"
         readinessProbe:
+          exec:
+            command:
+            - bash
+            - -ec
+            - exec pg_isready -U "postgres" -h 127.0.0.1 -p 5432 && [ -f /opt/bitnami/postgresql/tmp/.initialized
+              ] || [ -f /bitnami/postgresql/.initialized ]
           failureThreshold: 6
           initialDelaySeconds: 5
@@ -192,14 +198,4 @@
           successThreshold: 1
           timeoutSeconds: 5
-          exec:
-            command:
-            - bash
-            - -ec
-            - 'exec pg_isready -U "postgres" -h 127.0.0.1 -p 5432
-
-              [ -f /opt/bitnami/postgresql/tmp/.initialized ] || [ -f /bitnami/postgresql/.initialized
-              ]
-
-              '
         resources:
           limits:
```

# case_127 · StatefulSet `my-gitea-postgresql-ha-postgresql`
*px_large_together_secpatch · proposed repair from px_large_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- container postgresql: securityContext
- container postgresql: livenessProbe
- container postgresql: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (70):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.metadata.annotations`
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

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 6 | 1 |
| kics | 12 | 7 |
| kubescape | 9 | 7 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe.exec.command[2]` | security setting |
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
@@ -175,4 +175,10 @@
           protocol: TCP
         livenessProbe:
+          exec:
+            command:
+            - bash
+            - -ec
+            - PGPASSWORD=$(cat /etc/postgres-password) psql -w -U "gitea" -d "gitea"
+              -h 127.0.0.1 -p 5432 -c "SELECT 1"
           failureThreshold: 6
           initialDelaySeconds: 30
@@ -180,10 +186,4 @@
           successThreshold: 1
           timeoutSeconds: 5
-          exec:
-            command:
-            - bash
-            - -ec
-            - PGPASSWORD=$POSTGRES_PASSWORD psql -w -U "gitea" -d "gitea" -h 127.0.0.1
-              -p 5432 -c "SELECT 1"
         readinessProbe:
           failureThreshold: 6
```

# case_127 · StatefulSet `my-gitea-postgresql-ha-postgresql`
*px_large_baseline_secpatch · proposed repair from px_large_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- container postgresql: securityContext
- container postgresql: livenessProbe
- container postgresql: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (12):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.containers[0].env[3].name`
- `$.spec.template.spec.containers[0].env[3].value`
- `$.spec.template.spec.containers[0].env[3].valueFrom`
- `$.spec.template.spec.containers[0].env[5].name`
- `$.spec.template.spec.containers[0].env[5].value`
- `$.spec.template.spec.containers[0].env[5].valueFrom`
- `$.spec.template.spec.containers[0].env[32].name`
- `$.spec.template.spec.containers[0].env[32].value`
- `$.spec.template.spec.containers[0].env[32].valueFrom`
- `$.spec.template.spec.containers[0].volumeMounts.length`
- `$.spec.template.spec.volumes.length`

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
+          runAsUser: 10000
           seccompProfile:
             type: RuntimeDefault
@@ -175,4 +175,10 @@
           protocol: TCP
         livenessProbe:
+          exec:
+            command:
+            - bash
+            - -ec
+            - PGPASSWORD=$(cat /etc/secrets/postgres-password) psql -w -U "gitea"
+              -d "gitea" -h 127.0.0.1 -p 5432 -c "SELECT 1"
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

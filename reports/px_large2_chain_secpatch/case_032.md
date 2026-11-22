# case_032 · StatefulSet `my-redmine-postgresql`
*px_large2_chain_secpatch · proposed repair from px_large2_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container postgresql: securityContext
- container postgresql: readinessProbe
- container postgresql: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (9):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.containers[0].env[5].name`
- `$.spec.template.spec.containers[0].env[5].value`
- `$.spec.template.spec.containers[0].env[5].valueFrom`
- `$.spec.template.spec.containers[0].env[6].name`
- `$.spec.template.spec.containers[0].env[6].value`
- `$.spec.template.spec.containers[0].env[6].valueFrom`
- `$.spec.template.spec.containers[0].volumeMounts.length`
- `$.spec.template.spec.volumes.length`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 6 | 1 |
| kics | 12 | 6 |
| kubescape | 8 | 6 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.exec.command.length` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.exec.command[2]` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.failureThreshold` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.initialDelaySeconds` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.periodSeconds` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.successThreshold` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.timeoutSeconds` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -51,4 +51,5 @@
         fsGroup: 1001
         fsGroupChangePolicy: Always
+        runAsUser: 10001
         supplementalGroups: []
         sysctls: []
@@ -58,5 +59,5 @@
       - name: postgresql
         image: docker.io/bitnami/postgresql:16.4.0-debian-12-r2
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
           allowPrivilegeEscalation: false
@@ -68,5 +69,5 @@
           runAsGroup: 1001
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10001
           seLinuxOptions: {}
           seccompProfile:
@@ -127,21 +128,11 @@
               -p 5432
         readinessProbe:
-          failureThreshold: 6
-          initialDelaySeconds: 5
-          periodSeconds: 10
-          successThreshold: 1
-          timeoutSeconds: 5
           exec:
             command:
             - /bin/sh
             - -c
-            - -e
-            - 'exec pg_isready -U "bn_redmine" -d "dbname=bitnami_redmine" -h 127.0.0.1
-              -p 5432
-
-              [ -f /opt/bitnami/postgresql/tmp/.initialized ] || [ -f /bitnami/postgresql/.initialized
+            - exec pg_isready -U "bn_redmine" -d "dbname=bitnami_redmine" -h 127.0.0.1
+              -p 5432 && [ -f /opt/bitnami/postgresql/tmp/.initialized ] || [ -f /bitnami/postgresql/.initialized
               ]
-
-              '
         resources:
           limits:
```

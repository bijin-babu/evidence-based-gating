# case_124 · StatefulSet `my-odoo-postgresql`
*px_large2_checkov_only_secpatch · proposed repair from px_large2_checkov_only_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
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
| `$.spec.template.spec.containers[0].securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.fsGroup` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -49,5 +49,5 @@
         nodeAffinity: null
       securityContext:
-        fsGroup: 1001
+        fsGroup: 10001
         fsGroupChangePolicy: Always
         supplementalGroups: []
@@ -58,5 +58,5 @@
       - name: postgresql
         image: docker.io/bitnami/postgresql:16.4.0-debian-12-r7
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
           allowPrivilegeEscalation: false
@@ -66,7 +66,7 @@
           privileged: false
           readOnlyRootFilesystem: true
-          runAsGroup: 1001
+          runAsGroup: 10001
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10001
           seLinuxOptions: {}
           seccompProfile:
@@ -127,16 +127,10 @@
               5432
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
             - 'exec pg_isready -U "bn_odoo" -d "dbname=bitnami_odoo" -h 127.0.0.1
-              -p 5432
+              -p 5432 &&
 
               [ -f /opt/bitnami/postgresql/tmp/.initialized ] || [ -f /bitnami/postgresql/.initialized
```

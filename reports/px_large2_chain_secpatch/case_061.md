# case_061 · StatefulSet `my-sonarqube-postgresql`
*px_large2_chain_secpatch · proposed repair from px_large2_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container my-sonarqube-postgresql: securityContext
- container my-sonarqube-postgresql: readinessProbe
- container my-sonarqube-postgresql: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (16):** review these by hand if they are needed

- `$.metadata.labels.app.kubernetes.io/part-of`
- `$.metadata.namespace`
- `$.spec.securityContext`
- `$.spec.template.metadata.labels.app.kubernetes.io/part-of`
- `$.spec.template.spec.affinity.podAntiAffinity.preferredDuringSchedulingIgnoredDuringExecution[0].podAffinityTerm.labelSelector.matchExpressions`
- `$.spec.template.spec.affinity.podAntiAffinity.preferredDuringSchedulingIgnoredDuringExecution[0].podAffinityTerm.labelSelector.matchLabels`
- `$.spec.template.spec.affinity.podAntiAffinity.preferredDuringSchedulingIgnoredDuringExecution[0].podAffinityTerm.namespaces[0]`
- `$.spec.template.spec.containers[0].env[4].name`
- `$.spec.template.spec.containers[0].env[4].value`
- `$.spec.template.spec.containers[0].env[4].valueFrom`
- `$.spec.template.spec.containers[0].env[6].name`
- `$.spec.template.spec.containers[0].env[6].value`
- `$.spec.template.spec.containers[0].env[6].valueFrom`
- `$.spec.template.spec.containers[0].envFrom`
- `$.spec.template.spec.containers[0].volumeMounts.length`
- `$.spec.template.spec.volumes.length`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 7 | 1 |
| kics | 13 | 6 |
| kubescape | 10 | 7 |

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
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -49,9 +49,10 @@
       securityContext:
         fsGroup: 1001
+        runAsUser: 10001
       automountServiceAccountToken: false
       containers:
       - name: my-sonarqube-postgresql
         image: docker.io/bitnami/postgresql:11.14.0-debian-10-r22
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         resources:
           limits:
@@ -66,6 +67,7 @@
             drop:
             - ALL
+          readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10001
           seccompProfile:
             type: RuntimeDefault
@@ -128,17 +130,7 @@
             - /bin/sh
             - -c
-            - -e
-            - 'exec pg_isready -U "sonarUser" -d "dbname=sonarDB" -h 127.0.0.1 -p
-              5432
-
-              [ -f /opt/bitnami/postgresql/tmp/.initialized ] || [ -f /bitnami/postgresql/.initialized
+            - exec pg_isready -U "sonarUser" -d "dbname=sonarDB" -h 127.0.0.1 -p 5432
+              && [ -f /opt/bitnami/postgresql/tmp/.initialized ] || [ -f /bitnami/postgresql/.initialized
               ]
-
-              '
-          initialDelaySeconds: 5
-          periodSeconds: 10
-          timeoutSeconds: 5
-          successThreshold: 1
-          failureThreshold: 6
         volumeMounts:
         - name: dshm
```

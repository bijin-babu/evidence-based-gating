# case_069 · StatefulSet `my-artifact-hub-postgresql`
*px_large_checkov_only_secpatch · proposed repair from px_large_checkov_only_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container my-artifact-hub-postgresql: securityContext
- container my-artifact-hub-postgresql: resources
- container my-artifact-hub-postgresql: readinessProbe
- container my-artifact-hub-postgresql: imagePullPolicy
- container init-chmod-data: securityContext
- container init-chmod-data: resources

**Skipped – proposed by the LLM but NOT applied (12):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.metadata.labels.release`
- `$.spec.template.metadata.name`
- `$.spec.template.spec.containers[0].env.length`
- `$.spec.template.spec.containers[0].env[5].name`
- `$.spec.template.spec.containers[0].env[5].value`
- `$.spec.template.spec.containers[0].env[5].valueFrom`
- `$.spec.template.spec.containers[0].env[6].name`
- `$.spec.template.spec.containers[0].env[6].value`
- `$.spec.template.spec.containers[0].envFrom`
- `$.spec.template.spec.initContainers[0].command[2]`
- `$.spec.template.spec.initContainers[0].image`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 15 | 2 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.exec.command.length` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.exec.command[2]` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.initContainers[0].resources.limits` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -30,4 +30,7 @@
       securityContext:
         fsGroup: 1001
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
       initContainers:
       - name: init-chmod-data
@@ -35,4 +38,7 @@
         imagePullPolicy: Always
         resources:
+          limits:
+            cpu: 250m
+            memory: 256Mi
           requests:
             cpu: 250m
@@ -45,4 +51,9 @@
           \ -R 1001:1001\nchmod -R 777 /dev/shm\n"
         securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
           runAsUser: 0
         volumeMounts:
@@ -55,11 +66,19 @@
       - name: my-artifact-hub-postgresql
         image: docker.io/artifacthub/postgres:latest
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
           requests:
             cpu: 250m
             memory: 256Mi
         securityContext:
-          runAsUser: 1001
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsUser: 10001
         env:
         - name: BITNAMI_DEBUG
@@ -101,13 +120,10 @@
             - /bin/sh
             - -c
-            - -e
-            - 'exec pg_isready -U "postgres" -d "hub" -h 127.0.0.1 -p 5432
-
-              '
+            - exec pg_isready -U "postgres" -d "hub" -h 127.0.0.1 -p 5432
+          failureThreshold: 6
           initialDelaySeconds: 5
           periodSeconds: 10
+          successThreshold: 1
           timeoutSeconds: 5
-          successThreshold: 1
-          failureThreshold: 6
         volumeMounts:
         - name: dshm
@@ -121,4 +137,5 @@
           medium: Memory
           sizeLimit: 1Gi
+      automountServiceAccountToken: false
   volumeClaimTemplates:
   - metadata:
```

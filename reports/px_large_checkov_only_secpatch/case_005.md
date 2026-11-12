# case_005 · StatefulSet `my-rabbitmq`
*px_large_checkov_only_secpatch · proposed repair from px_large_checkov_only_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container rabbitmq: securityContext
- container rabbitmq: livenessProbe
- container rabbitmq: readinessProbe
- container rabbitmq: imagePullPolicy
- container prepare-plugins-dir: securityContext
- container prepare-plugins-dir: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (9):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers[0].env.length`
- `$.spec.template.spec.containers[0].env[16].name`
- `$.spec.template.spec.containers[0].env[16].value`
- `$.spec.template.spec.containers[0].env[16].valueFrom`
- `$.spec.template.spec.containers[0].volumeMounts.length`
- `$.spec.template.spec.initContainers[0].args[1]`
- `$.spec.template.spec.volumes.length`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 7 | 2 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe.exec.command[2]` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.exec.command[2]` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.initContainers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.fsGroup` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -47,5 +47,5 @@
       automountServiceAccountToken: true
       securityContext:
-        fsGroup: 1001
+        fsGroup: 10001
         fsGroupChangePolicy: Always
         supplementalGroups: []
@@ -56,5 +56,5 @@
       - name: prepare-plugins-dir
         image: docker.io/bitnami/rabbitmq:3.13.7-debian-12-r2
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         resources:
           limits:
@@ -72,7 +72,7 @@
             - ALL
           readOnlyRootFilesystem: true
-          runAsGroup: 1001
+          runAsGroup: 10001
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10001
           seLinuxOptions: null
           seccompProfile:
@@ -105,5 +105,5 @@
       - name: rabbitmq
         image: docker.io/bitnami/rabbitmq:3.13.7-debian-12-r2
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
           allowPrivilegeEscalation: false
@@ -112,7 +112,7 @@
             - ALL
           readOnlyRootFilesystem: true
-          runAsGroup: 1001
+          runAsGroup: 10001
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10001
           seLinuxOptions: null
           seccompProfile:
@@ -189,4 +189,9 @@
           containerPort: 9419
         livenessProbe:
+          exec:
+            command:
+            - sh
+            - -ec
+            - curl -f --user user:$(cat /etc/secrets/rabbitmq-password) 127.0.0.1:15672/api/health/checks/virtual-hosts
           failureThreshold: 6
           initialDelaySeconds: 120
@@ -194,10 +199,10 @@
           successThreshold: 1
           timeoutSeconds: 20
+        readinessProbe:
           exec:
             command:
             - sh
             - -ec
-            - curl -f --user user:$RABBITMQ_PASSWORD 127.0.0.1:15672/api/health/checks/virtual-hosts
-        readinessProbe:
+            - curl -f --user user:$(cat /etc/secrets/rabbitmq-password) 127.0.0.1:15672/api/health/checks/local-alarms
           failureThreshold: 3
           initialDelaySeconds: 10
@@ -205,9 +210,4 @@
           successThreshold: 1
           timeoutSeconds: 20
-          exec:
-            command:
-            - sh
-            - -ec
-            - curl -f --user user:$RABBITMQ_PASSWORD 127.0.0.1:15672/api/health/checks/local-alarms
         resources:
           limits:
```

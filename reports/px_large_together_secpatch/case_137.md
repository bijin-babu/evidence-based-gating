# case_137 · StatefulSet `my-nacos-mysql-secondary`
*px_large_together_secpatch · proposed repair from px_large_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container mysql: securityContext
- container mysql: resources
- container mysql: livenessProbe
- container mysql: readinessProbe
- container mysql: startupProbe
- container mysql: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (10):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.containers[0].env[6].name`
- `$.spec.template.spec.containers[0].env[6].value`
- `$.spec.template.spec.containers[0].env[6].valueFrom`
- `$.spec.template.spec.containers[0].env[7].name`
- `$.spec.template.spec.containers[0].env[7].value`
- `$.spec.template.spec.containers[0].env[7].valueFrom`
- `$.spec.template.spec.containers[0].volumeMounts.length`
- `$.spec.template.spec.initContainers`
- `$.spec.template.spec.volumes.length`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 15 | 1 |
| kics | 19 | 5 |
| kubescape | 22 | 8 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe.exec.command[2]` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.exec.command[2]` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.cpu` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.memory` | security setting |
| `$.spec.template.spec.containers[0].resources.requests.cpu` | security setting |
| `$.spec.template.spec.containers[0].resources.requests.memory` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].startupProbe.exec.command[2]` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -26,4 +26,5 @@
       annotations:
         checksum/configuration: af1b7274dd944d53e02f55bf9520343698ecd7c79a9525c72e059c35a0078f2a
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app.kubernetes.io/name: mysql
@@ -49,13 +50,20 @@
       securityContext:
         fsGroup: 1001
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
       initContainers: null
       containers:
       - name: mysql
         image: docker.io/bitnami/mysql:8.0.32-debian-11-r8
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
           allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10001
         env:
         - name: BITNAMI_DEBUG
@@ -88,4 +96,10 @@
           containerPort: 3306
         livenessProbe:
+          exec:
+            command:
+            - /bin/bash
+            - -ec
+            - password_aux="$(cat ${MYSQL_MASTER_ROOT_PASSWORD_FILE})"; mysqladmin
+              status -uroot -p"${password_aux}"
           failureThreshold: 3
           initialDelaySeconds: 5
@@ -93,12 +107,11 @@
           successThreshold: 1
           timeoutSeconds: 1
+        readinessProbe:
           exec:
             command:
             - /bin/bash
             - -ec
-            - "password_aux=\"${MYSQL_MASTER_ROOT_PASSWORD:-}\"\nif [[ -f \"${MYSQL_MASTER_ROOT_PASSWORD_FILE:-}\"\
-              \ ]]; then\n    password_aux=$(cat \"$MYSQL_MASTER_ROOT_PASSWORD_FILE\"\
-              )\nfi\nmysqladmin status -uroot -p\"${password_aux}\"\n"
-        readinessProbe:
+            - password_aux="$(cat ${MYSQL_MASTER_ROOT_PASSWORD_FILE})"; mysqladmin
+              status -uroot -p"${password_aux}"
           failureThreshold: 3
           initialDelaySeconds: 5
@@ -106,12 +119,11 @@
           successThreshold: 1
           timeoutSeconds: 1
+        startupProbe:
           exec:
             command:
             - /bin/bash
             - -ec
-            - "password_aux=\"${MYSQL_MASTER_ROOT_PASSWORD:-}\"\nif [[ -f \"${MYSQL_MASTER_ROOT_PASSWORD_FILE:-}\"\
-              \ ]]; then\n    password_aux=$(cat \"$MYSQL_MASTER_ROOT_PASSWORD_FILE\"\
-              )\nfi\nmysqladmin status -uroot -p\"${password_aux}\"\n"
-        startupProbe:
+            - password_aux="$(cat ${MYSQL_MASTER_ROOT_PASSWORD_FILE})"; mysqladmin
+              status -uroot -p"${password_aux}"
           failureThreshold: 15
           initialDelaySeconds: 15
@@ -119,14 +131,11 @@
           successThreshold: 1
           timeoutSeconds: 1
-          exec:
-            command:
-            - /bin/bash
-            - -ec
-            - "password_aux=\"${MYSQL_MASTER_ROOT_PASSWORD:-}\"\nif [[ -f \"${MYSQL_MASTER_ROOT_PASSWORD_FILE:-}\"\
-              \ ]]; then\n    password_aux=$(cat \"$MYSQL_MASTER_ROOT_PASSWORD_FILE\"\
-              )\nfi\nmysqladmin status -uroot -p\"${password_aux}\"\n"
         resources:
-          limits: {}
-          requests: {}
+          limits:
+            cpu: 500m
+            memory: 1Gi
+          requests:
+            cpu: 250m
+            memory: 512Mi
         volumeMounts:
         - name: data
@@ -141,2 +150,3 @@
       - name: data
         emptyDir: {}
+      automountServiceAccountToken: false
```

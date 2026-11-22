# case_002 · Job `my-zammad-init-14c4ad06-2fb1-4665-af44-afab0cb319c1`
*px_large2_together_secpatch · proposed repair from px_large2_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container zammad-volume-permissions: securityContext
- container zammad-volume-permissions: resources
- container zammad-volume-permissions: imagePullPolicy
- container postgresql-init: securityContext
- container postgresql-init: resources
- container postgresql-init: imagePullPolicy
- container elasticsearch-init: securityContext
- container elasticsearch-init: resources
- container elasticsearch-init: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (23):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.containers[0].command[2]`
- `$.spec.template.spec.containers[1].env[0].name`
- `$.spec.template.spec.containers[1].env[0].value`
- `$.spec.template.spec.containers[1].env[0].valueFrom`
- `$.spec.template.spec.containers[1].env[2].value`
- `$.spec.template.spec.containers[1].env[3].value`
- `$.spec.template.spec.containers[1].env[4].name`
- `$.spec.template.spec.containers[1].env[4].value`
- `$.spec.template.spec.containers[1].env[4].valueFrom`
- `$.spec.template.spec.containers[1].env[5].value`
- `$.spec.template.spec.containers[1].volumeMounts.length`
- `$.spec.template.spec.containers[2].env[0].name`
- `$.spec.template.spec.containers[2].env[0].value`
- `$.spec.template.spec.containers[2].env[0].valueFrom`
- `$.spec.template.spec.containers[2].env[2].value`
- `$.spec.template.spec.containers[2].env[3].value`
- `$.spec.template.spec.containers[2].env[4].name`
- `$.spec.template.spec.containers[2].env[4].value`
- `$.spec.template.spec.containers[2].env[4].valueFrom`
- `$.spec.template.spec.containers[2].env[5].value`
- `$.spec.template.spec.containers[2].volumeMounts.length`
- `$.spec.template.spec.volumes.length`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 14 | 1 |
| kics | 16 | 4 |
| kubescape | 22 | 8 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.privileged` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[1].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[1].resources` | security setting |
| `$.spec.template.spec.containers[1].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[1].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[2].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[2].resources` | security setting |
| `$.spec.template.spec.containers[2].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[2].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.fsGroup` | security setting |
| `$.spec.template.spec.securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -25,9 +25,9 @@
     spec:
       securityContext:
-        fsGroup: 1000
+        fsGroup: 10000
         fsGroupChangePolicy: Always
-        runAsGroup: 1000
+        runAsGroup: 10000
         runAsNonRoot: true
-        runAsUser: 1000
+        runAsUser: 10000
         seccompProfile:
           type: RuntimeDefault
@@ -36,5 +36,5 @@
       - name: zammad-volume-permissions
         image: alpine:3.20.2
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         command:
         - /bin/sh
@@ -47,8 +47,9 @@
             drop:
             - ALL
-          privileged: true
+          privileged: false
           readOnlyRootFilesystem: true
-          runAsNonRoot: false
-          runAsUser: 0
+          runAsNonRoot: true
+          runAsUser: 10000
+          allowPrivilegeEscalation: false
         volumeMounts:
         - name: my-zammad-tmp
@@ -56,7 +57,14 @@
         - name: my-zammad-tmp
           mountPath: /opt/zammad/tmp
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
       - name: postgresql-init
         image: ghcr.io/zammad/zammad:6.3.1-156
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
           allowPrivilegeEscalation: false
@@ -66,4 +74,6 @@
           privileged: false
           readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
         env:
         - name: REDIS_PASSWORD
@@ -96,7 +106,14 @@
           readOnly: true
           subPath: postgresql-init
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
       - name: elasticsearch-init
         image: ghcr.io/zammad/zammad:6.3.1-156
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
           allowPrivilegeEscalation: false
@@ -106,4 +123,6 @@
           privileged: false
           readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
         env:
         - name: REDIS_PASSWORD
@@ -138,4 +157,11 @@
           readOnly: true
           subPath: elasticsearch-init
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
       volumes:
       - name: my-zammad-tmp
@@ -146,2 +172,3 @@
           name: my-zammad-init
           defaultMode: 493
+      automountServiceAccountToken: false
```

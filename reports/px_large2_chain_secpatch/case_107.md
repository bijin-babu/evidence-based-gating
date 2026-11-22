# case_107 · StatefulSet `my-graylog-mongodb-arbiter`
*px_large2_chain_secpatch · proposed repair from px_large2_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container mongodb-arbiter: securityContext
- container mongodb-arbiter: resources
- container mongodb-arbiter: imagePullPolicy
- annotation container.apparmor.security.beta.kubernetes.io/mongodb-arbiter

**Skipped – proposed by the LLM but NOT applied (6):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.containers[0].env[10].value`
- `$.spec.template.updateStrategy`
- `$.spec.updateStrategy`
- `$.spec.volumeMounts`
- `$.spec.volumes`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 15 | 1 |
| kics | 19 | 4 |
| kubescape | 24 | 10 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.cpu` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.memory` | security setting |
| `$.spec.template.spec.containers[0].resources.requests.cpu` | security setting |
| `$.spec.template.spec.containers[0].resources.requests.memory` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seLinuxOptions` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seccompProfile` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -28,4 +28,6 @@
         app.kubernetes.io/managed-by: Helm
         app.kubernetes.io/component: arbiter
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/mongodb-arbiter: runtime/default
     spec:
       serviceAccountName: my-graylog-mongodb
@@ -45,4 +47,5 @@
       securityContext:
         fsGroup: 1001
+        runAsUser: 10001
         sysctls: []
       initContainers: null
@@ -50,8 +53,17 @@
       - name: mongodb-arbiter
         image: docker.io/bitnami/mongodb:6.0.4-debian-11-r0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10001
+          seLinuxOptions:
+            level: s0
+          seccompProfile:
+            type: RuntimeDefault
         env:
         - name: BITNAMI_DEBUG
@@ -101,4 +113,9 @@
             port: mongodb
         resources:
-          limits: {}
-          requests: {}
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
+      automountServiceAccountToken: false
```

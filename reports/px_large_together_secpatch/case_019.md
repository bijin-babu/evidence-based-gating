# case_019 · StatefulSet `my-fluentd`
*px_large_together_secpatch · proposed repair from px_large_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container fluentd: securityContext
- container fluentd: imagePullPolicy
- container tmp-dir-permissions: securityContext
- container tmp-dir-permissions: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (1):** review these by hand if they are needed

- `$.metadata.namespace`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 8 | 2 |
| kics | 14 | 6 |
| kubescape | 10 | 9 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seccompProfile.type` | security setting |
| `$.spec.template.spec.initContainers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.privileged` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -41,4 +41,6 @@
         fsGroup: 1001
         fsGroupChangePolicy: Always
+        runAsNonRoot: true
+        runAsUser: 10001
         supplementalGroups: []
         sysctls: []
@@ -59,5 +61,5 @@
       - name: tmp-dir-permissions
         image: docker.io/bitnami/fluentd:1.17.1-debian-12-r0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         command:
         - sh
@@ -78,5 +80,11 @@
         securityContext:
           allowPrivilegeEscalation: false
-          runAsUser: 0
+          capabilities:
+            drop:
+            - ALL
+          privileged: false
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
         volumeMounts:
         - name: empty-dir
@@ -87,5 +95,5 @@
       - name: fluentd
         image: docker.io/bitnami/fluentd:1.17.1-debian-12-r0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
           allowPrivilegeEscalation: false
@@ -96,8 +104,9 @@
           readOnlyRootFilesystem: true
           runAsGroup: 1001
-          runAsUser: 1001
+          runAsNonRoot: true
+          runAsUser: 10001
           seLinuxOptions: {}
           seccompProfile:
-            type: RuntimeDefault
+            type: Localhost
         env:
         - name: BITNAMI_DEBUG
```

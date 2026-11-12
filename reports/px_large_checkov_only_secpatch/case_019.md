# case_019 · StatefulSet `my-fluentd`
*px_large_checkov_only_secpatch · proposed repair from px_large_checkov_only_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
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
| checkov | 8 | 1 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities.drop.length` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.initContainers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -41,4 +41,5 @@
         fsGroup: 1001
         fsGroupChangePolicy: Always
+        runAsUser: 10000
         supplementalGroups: []
         sysctls: []
@@ -59,5 +60,5 @@
       - name: tmp-dir-permissions
         image: docker.io/bitnami/fluentd:1.17.1-debian-12-r0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         command:
         - sh
@@ -78,4 +79,9 @@
         securityContext:
           allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+            - NET_RAW
+          readOnlyRootFilesystem: true
           runAsUser: 0
         volumeMounts:
@@ -87,5 +93,5 @@
       - name: fluentd
         image: docker.io/bitnami/fluentd:1.17.1-debian-12-r0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
           allowPrivilegeEscalation: false
@@ -93,8 +99,9 @@
             drop:
             - ALL
+            - NET_RAW
           privileged: false
           readOnlyRootFilesystem: true
           runAsGroup: 1001
-          runAsUser: 1001
+          runAsUser: 10000
           seLinuxOptions: {}
           seccompProfile:
```

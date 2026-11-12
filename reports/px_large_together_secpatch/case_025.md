# case_025 · StatefulSet `my-camunda-platform-elasticsearch-master`
*px_large_together_secpatch · proposed repair from px_large_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container elasticsearch: securityContext
- container elasticsearch: imagePullPolicy
- container sysctl: securityContext
- container sysctl: imagePullPolicy
- container copy-default-plugins: securityContext
- container copy-default-plugins: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (4):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.networkPolicy`
- `$.spec.podDisruptionBudget`
- `$.spec.template.spec.containers[0].env[7].value`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 10 | 1 |
| kics | 18 | 7 |
| kubescape | 11 | 5 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities.drop.length` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seLinuxOptions.level` | security setting |
| `$.spec.template.spec.initContainers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.privileged` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.seLinuxOptions` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.seccompProfile` | security setting |
| `$.spec.template.spec.initContainers[1].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[1].securityContext.capabilities.drop.length` | security setting |
| `$.spec.template.spec.initContainers[1].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -44,4 +44,5 @@
         fsGroup: 1001
         fsGroupChangePolicy: Always
+        runAsUser: 10001
         supplementalGroups: []
         sysctls: []
@@ -49,5 +50,5 @@
       - name: sysctl
         image: docker.io/bitnami/os-shell:12-debian-12-r18
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         command:
         - /bin/bash
@@ -58,6 +59,17 @@
           \ -gt \"$CURRENT\" ]; then\n    sysctl -w fs.file-max=65536;\nfi;\n"
         securityContext:
-          privileged: true
-          runAsUser: 0
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+            - NET_RAW
+          privileged: false
+          readOnlyRootFilesystem: true
+          runAsGroup: 1001
+          runAsNonRoot: true
+          runAsUser: 10001
+          seLinuxOptions: {}
+          seccompProfile:
+            type: RuntimeDefault
         resources:
           limits:
@@ -71,5 +83,5 @@
       - name: copy-default-plugins
         image: docker.io/bitnami/elasticsearch:8.12.2
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
           allowPrivilegeEscalation: false
@@ -77,9 +89,10 @@
             drop:
             - ALL
+            - NET_RAW
           privileged: false
           readOnlyRootFilesystem: true
           runAsGroup: 1001
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10001
           seLinuxOptions: {}
           seccompProfile:
@@ -109,5 +122,5 @@
       - name: elasticsearch
         image: docker.io/bitnami/elasticsearch:8.12.2
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
           allowPrivilegeEscalation: false
@@ -115,10 +128,12 @@
             drop:
             - ALL
+            - NET_RAW
           privileged: false
           readOnlyRootFilesystem: true
           runAsGroup: 1001
           runAsNonRoot: true
-          runAsUser: 1001
-          seLinuxOptions: {}
+          runAsUser: 10001
+          seLinuxOptions:
+            level: sandbox
           seccompProfile:
             type: RuntimeDefault
```

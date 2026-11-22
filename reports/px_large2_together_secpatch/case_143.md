# case_143 · Deployment `my-spring-cloud-dataflow-server`
*px_large2_together_secpatch · proposed repair from px_large2_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container server: securityContext
- container server: imagePullPolicy
- container wait-for-backends: securityContext
- container wait-for-backends: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (2):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 6 | 1 |
| kics | 9 | 4 |
| kubescape | 11 | 8 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seLinuxOptions.level` | security setting |
| `$.spec.template.spec.initContainers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seLinuxOptions` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -50,4 +50,7 @@
         fsGroup: 1001
         fsGroupChangePolicy: Always
+        runAsUser: 10001
+        seLinuxOptions:
+          level: sandbox
         supplementalGroups: []
         sysctls: []
@@ -55,5 +58,5 @@
       - name: wait-for-backends
         image: docker.io/bitnami/kubectl:1.31.1-debian-12-r1
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         command:
         - /scripts/wait-for-backends.sh
@@ -67,5 +70,5 @@
           runAsGroup: 1001
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10001
           seLinuxOptions: {}
           seccompProfile:
@@ -90,5 +93,5 @@
       - name: server
         image: docker.io/bitnami/spring-cloud-dataflow:2.11.4-debian-12-r5
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
           allowPrivilegeEscalation: false
@@ -100,6 +103,7 @@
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

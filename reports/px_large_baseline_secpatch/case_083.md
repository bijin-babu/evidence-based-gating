# case_083 · StatefulSet `my-spring-cloud-dataflow-rabbitmq`
*px_large_baseline_secpatch · proposed repair from px_large_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container rabbitmq: securityContext
- container rabbitmq: imagePullPolicy
- container prepare-plugins-dir: securityContext
- container prepare-plugins-dir: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (8):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers[0].lifecycle.preStop.exec.command[2]`
- `$.spec.template.spec.initContainers[0].args[1]`
- `$.spec.template.updateStrategy`
- `$.spec.template.volumeClaimTemplates`
- `$.spec.updateStrategy`
- `$.spec.volumeClaimTemplates`

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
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
           seccompProfile:
             type: RuntimeDefault
@@ -104,5 +104,5 @@
       - name: rabbitmq
         image: docker.io/bitnami/rabbitmq:3.13.7-debian-12-r2
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
           allowPrivilegeEscalation: false
@@ -111,7 +111,7 @@
             - ALL
           readOnlyRootFilesystem: true
-          runAsGroup: 1001
+          runAsGroup: 10001
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10001
           seccompProfile:
             type: RuntimeDefault
```

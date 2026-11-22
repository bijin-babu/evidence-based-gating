# case_143 · Deployment `my-spring-cloud-dataflow-server`
*px_large2_baseline_secpatch · proposed repair from px_large2_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- container server: securityContext
- container server: imagePullPolicy
- container wait-for-backends: securityContext
- container wait-for-backends: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (4):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers[0].env[6].value`
- `$.spec.template.spec.containers[0].env[10].value`

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.initContainers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -55,5 +55,5 @@
       - name: wait-for-backends
         image: docker.io/bitnami/kubectl:1.31.1-debian-12-r1
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         command:
         - /scripts/wait-for-backends.sh
@@ -67,5 +67,5 @@
           runAsGroup: 1001
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10010
           seLinuxOptions: {}
           seccompProfile:
@@ -90,5 +90,5 @@
       - name: server
         image: docker.io/bitnami/spring-cloud-dataflow:2.11.4-debian-12-r5
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
           allowPrivilegeEscalation: false
@@ -100,5 +100,5 @@
           runAsGroup: 1001
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10010
           seLinuxOptions: {}
           seccompProfile:
```

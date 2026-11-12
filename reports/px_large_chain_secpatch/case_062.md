# case_062 · StatefulSet `my-zookeeper`
*px_large_chain_secpatch · proposed repair from px_large_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container zookeeper: securityContext
- container zookeeper: imagePullPolicy
- annotation container.apparmor.security.beta.kubernetes.io/zookeeper

**Skipped – proposed by the LLM but NOT applied (5):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.affinity.nodeAffinity`
- `$.spec.template.spec.affinity.podAffinity`
- `$.spec.template.spec.containers[0].env[14].value`
- `$.spec.template.spec.initContainers`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 5 | 1 |
| kics | 10 | 5 |
| kubescape | 7 | 6 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -27,5 +27,6 @@
   template:
     metadata:
-      annotations: null
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/zookeeper: runtime/default
       labels:
         app.kubernetes.io/instance: my-zookeeper
@@ -55,4 +56,5 @@
         fsGroup: 1001
         fsGroupChangePolicy: Always
+        runAsUser: 10001
         supplementalGroups: []
         sysctls: []
@@ -61,5 +63,5 @@
       - name: zookeeper
         image: docker.io/bitnami/zookeeper:3.9.2-debian-12-r12
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
           allowPrivilegeEscalation: false
@@ -71,5 +73,5 @@
           runAsGroup: 1001
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10001
           seLinuxOptions: {}
           seccompProfile:
```

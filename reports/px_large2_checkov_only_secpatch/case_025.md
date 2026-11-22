# case_025 · Deployment `my-wordpress`
*px_large2_checkov_only_secpatch · proposed repair from px_large2_checkov_only_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- container wordpress: securityContext
- container wordpress: imagePullPolicy
- container prepare-base-dir: securityContext
- container prepare-base-dir: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (9):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.containers[0].env[7].name`
- `$.spec.template.spec.containers[0].env[7].value`
- `$.spec.template.spec.containers[0].env[7].valueFrom`
- `$.spec.template.spec.containers[0].env[9].name`
- `$.spec.template.spec.containers[0].env[9].value`
- `$.spec.template.spec.containers[0].env[9].valueFrom`
- `$.spec.template.spec.containers[0].volumeMounts.length`
- `$.spec.template.spec.volumes.length`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 6 | 1 |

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
@@ -53,5 +53,5 @@
       - name: prepare-base-dir
         image: docker.io/bitnami/wordpress:6.6.2-debian-12-r1
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         resources:
           limits:
@@ -72,5 +72,5 @@
           runAsGroup: 1001
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10000
           seLinuxOptions: {}
           seccompProfile:
@@ -98,5 +98,5 @@
       - name: wordpress
         image: docker.io/bitnami/wordpress:6.6.2-debian-12-r1
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
           allowPrivilegeEscalation: false
@@ -108,5 +108,5 @@
           runAsGroup: 1001
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10000
           seLinuxOptions: {}
           seccompProfile:
```

# case_010 · Deployment `my-drupal`
*px_large_checkov_only_secpatch · proposed repair from px_large_checkov_only_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- container my-drupal: securityContext
- container my-drupal: imagePullPolicy
- container prepare-base-dir: securityContext
- container prepare-base-dir: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (6):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.containers[0].env[8].valueFrom`
- `$.spec.template.spec.containers[0].env[12].valueFrom`
- `$.spec.template.spec.containers[0].volumeMounts.length`
- `$.spec.template.spec.initContainers[0].args[1]`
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
@@ -54,5 +54,5 @@
       - name: prepare-base-dir
         image: docker.io/bitnami/drupal:11.0.4-debian-12-r0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         resources:
           limits:
@@ -73,5 +73,5 @@
           runAsGroup: 1001
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10000
           seLinuxOptions: {}
           seccompProfile:
@@ -96,5 +96,5 @@
       - name: my-drupal
         image: docker.io/bitnami/drupal:11.0.4-debian-12-r0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
           allowPrivilegeEscalation: false
@@ -106,5 +106,5 @@
           runAsGroup: 1001
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10000
           seLinuxOptions: {}
           seccompProfile:
```

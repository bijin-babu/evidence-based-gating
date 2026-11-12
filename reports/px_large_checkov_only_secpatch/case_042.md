# case_042 · Deployment `my-harbor-jobservice`
*px_large_checkov_only_secpatch · proposed repair from px_large_checkov_only_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- container jobservice: securityContext
- container jobservice: resources
- container jobservice: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (12):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.containers[0].env[0].name`
- `$.spec.template.spec.containers[0].env[0].value`
- `$.spec.template.spec.containers[0].env[0].valueFrom`
- `$.spec.template.spec.containers[0].volumeMounts.length`
- `$.spec.template.spec.containers[0].volumeMounts[1].mountPath`
- `$.spec.template.spec.containers[0].volumeMounts[1].name`
- `$.spec.template.spec.containers[0].volumeMounts[1].subPath`
- `$.spec.template.spec.volumes.length`
- `$.spec.template.spec.volumes[1].name`
- `$.spec.template.spec.volumes[1].persistentVolumeClaim`
- `$.spec.template.spec.volumes[1].secret`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 10 | 2 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -53,5 +53,5 @@
       - name: jobservice
         image: goharbor/harbor-jobservice:v2.11.1
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         livenessProbe:
           httpGet:
@@ -80,4 +80,5 @@
             - ALL
           privileged: false
+          readOnlyRootFilesystem: true
           runAsNonRoot: true
           seccompProfile:
@@ -97,4 +98,11 @@
           mountPath: /var/log/jobs
           subPath: null
+        resources:
+          limits:
+            cpu: '1'
+            memory: 512Mi
+          requests:
+            cpu: 500m
+            memory: 256Mi
       volumes:
       - name: jobservice-config
```

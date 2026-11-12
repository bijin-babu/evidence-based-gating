# case_042 · Deployment `my-harbor-jobservice`
*px_large_chain_secpatch · proposed repair from px_large_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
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
| kics | 13 | 6 |
| kubescape | 16 | 7 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -46,6 +46,8 @@
     spec:
       securityContext:
+        fsGroup: 10000
         runAsUser: 10000
-        fsGroup: 10000
+        seccompProfile:
+          type: RuntimeDefault
       automountServiceAccountToken: false
       terminationGracePeriodSeconds: 120
@@ -53,5 +55,5 @@
       - name: jobservice
         image: goharbor/harbor-jobservice:v2.11.1
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         livenessProbe:
           httpGet:
@@ -80,5 +82,7 @@
             - ALL
           privileged: false
+          readOnlyRootFilesystem: true
           runAsNonRoot: true
+          runAsUser: 10000
           seccompProfile:
             type: RuntimeDefault
@@ -97,4 +101,11 @@
           mountPath: /var/log/jobs
           subPath: null
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
       volumes:
       - name: jobservice-config
```

# case_044 · Deployment `my-datahub-datahub-gms`
*px_large2_together_secpatch · proposed repair from px_large2_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container datahub-gms: securityContext
- container datahub-gms: resources
- container datahub-gms: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (132):** review these by hand if they are needed

- `$.metadata.annotations`
- `$.metadata.namespace`
- `$.spec.template.spec.containers[0].env.length`
- `$.spec.template.spec.containers[0].env[12].name`
- `$.spec.template.spec.containers[0].env[12].value`
- `$.spec.template.spec.containers[0].env[12].valueFrom`
- `$.spec.template.spec.containers[0].env[13].name`
- `$.spec.template.spec.containers[0].env[13].value`
- `$.spec.template.spec.containers[0].env[14].name`
- `$.spec.template.spec.containers[0].env[14].value`
- `$.spec.template.spec.containers[0].env[15].name`
- `$.spec.template.spec.containers[0].env[15].value`
- `$.spec.template.spec.containers[0].env[16].name`
- `$.spec.template.spec.containers[0].env[16].value`
- `$.spec.template.spec.containers[0].env[17].name`
- `$.spec.template.spec.containers[0].env[17].value`
- `$.spec.template.spec.containers[0].env[18].name`
- `$.spec.template.spec.containers[0].env[18].value`
- `$.spec.template.spec.containers[0].env[19].name`
- `$.spec.template.spec.containers[0].env[20].name`
- `$.spec.template.spec.containers[0].env[20].value`
- `$.spec.template.spec.containers[0].env[21].name`
- `$.spec.template.spec.containers[0].env[21].value`
- `$.spec.template.spec.containers[0].env[22].name`
- `$.spec.template.spec.containers[0].env[22].value`
- `$.spec.template.spec.containers[0].env[23].name`
- `$.spec.template.spec.containers[0].env[23].value`
- `$.spec.template.spec.containers[0].env[24].name`
- `$.spec.template.spec.containers[0].env[24].value`
- `$.spec.template.spec.containers[0].env[25].name`
- `$.spec.template.spec.containers[0].env[26].name`
- `$.spec.template.spec.containers[0].env[26].value`
- `$.spec.template.spec.containers[0].env[27].name`
- `$.spec.template.spec.containers[0].env[27].value`
- `$.spec.template.spec.containers[0].env[28].name`
- `$.spec.template.spec.containers[0].env[28].value`
- `$.spec.template.spec.containers[0].env[29].name`
- `$.spec.template.spec.containers[0].env[29].value`
- `$.spec.template.spec.containers[0].env[30].name`
- `$.spec.template.spec.containers[0].env[30].value`
- `$.spec.template.spec.containers[0].env[31].name`
- `$.spec.template.spec.containers[0].env[31].value`
- `$.spec.template.spec.containers[0].env[32].name`
- `$.spec.template.spec.containers[0].env[32].value`
- `$.spec.template.spec.containers[0].env[33].name`
- `$.spec.template.spec.containers[0].env[33].value`
- `$.spec.template.spec.containers[0].env[34].name`
- `$.spec.template.spec.containers[0].env[34].value`
- `$.spec.template.spec.containers[0].env[35].name`
- `$.spec.template.spec.containers[0].env[35].value`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 14 | 2 |
| kics | 16 | 5 |
| kubescape | 19 | 9 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.cpu` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seccompProfile` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -31,12 +31,22 @@
         ip: 192.168.0.104
       serviceAccountName: my-datahub-datahub-gms
-      securityContext: {}
+      securityContext:
+        runAsUser: 10001
       volumes: null
       initContainers: null
       containers:
       - name: datahub-gms
-        securityContext: {}
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
+          seccompProfile:
+            type: RuntimeDefault
         image: docker.io/acryldata/datahub-gms:v0.14.0.2
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         ports:
         - name: http
@@ -231,6 +241,8 @@
         resources:
           limits:
+            cpu: 500m
             memory: 2Gi
           requests:
             cpu: 100m
             memory: 1Gi
+      automountServiceAccountToken: false
```

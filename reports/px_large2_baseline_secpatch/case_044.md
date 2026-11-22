# case_044 · Deployment `my-datahub-datahub-gms`
*px_large2_baseline_secpatch · proposed repair from px_large2_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container datahub-gms: securityContext
- container datahub-gms: resources
- container datahub-gms: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (3):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.containers[0].volumeMounts`
- `$.spec.template.spec.volumes`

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
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -31,12 +31,21 @@
         ip: 192.168.0.104
       serviceAccountName: my-datahub-datahub-gms
-      securityContext: {}
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
       volumes: null
       initContainers: null
       containers:
       - name: datahub-gms
-        securityContext: {}
+        securityContext:
+          allowPrivilegeEscalation: false
+          runAsNonRoot: true
+          runAsUser: 10000
+          readOnlyRootFilesystem: true
+          capabilities:
+            drop:
+            - ALL
         image: docker.io/acryldata/datahub-gms:v0.14.0.2
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         ports:
         - name: http
@@ -231,6 +240,8 @@
         resources:
           limits:
+            cpu: 500m
             memory: 2Gi
           requests:
             cpu: 100m
             memory: 1Gi
+      automountServiceAccountToken: false
```

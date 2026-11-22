# case_100 · Deployment `my-datahub-acryl-datahub-actions`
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
- container acryl-datahub-actions: securityContext
- container acryl-datahub-actions: resources
- container acryl-datahub-actions: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (6):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.containers[0].volumeMounts`
- `$.spec.template.spec.livenessProbe`
- `$.spec.template.spec.readinessProbe`
- `$.spec.template.spec.seccompProfile`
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
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -23,12 +23,20 @@
       terminationGracePeriodSeconds: 150
       serviceAccountName: default
-      securityContext: {}
+      securityContext:
+        runAsUser: 1000
       volumes: null
       initContainers: null
       containers:
       - name: acryl-datahub-actions
-        securityContext: {}
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
         image: docker.io/acryldata/datahub-actions:v0.1.0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         ports:
         - name: http
@@ -80,6 +88,8 @@
         resources:
           limits:
+            cpu: 500m
             memory: 512Mi
           requests:
             cpu: 300m
             memory: 256Mi
+      automountServiceAccountToken: false
```

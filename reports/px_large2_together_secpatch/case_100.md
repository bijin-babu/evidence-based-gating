# case_100 · Deployment `my-datahub-acryl-datahub-actions`
*px_large2_together_secpatch · proposed repair from px_large2_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container acryl-datahub-actions: securityContext
- container acryl-datahub-actions: resources
- container acryl-datahub-actions: livenessProbe
- container acryl-datahub-actions: readinessProbe
- container acryl-datahub-actions: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (7):** review these by hand if they are needed

- `$.metadata.annotations`
- `$.metadata.namespace`
- `$.spec.template.spec.containers[0].env[18].value`
- `$.spec.template.spec.containers[0].env[18].valueFrom`
- `$.spec.template.spec.containers[0].volumeMounts`
- `$.spec.template.spec.initContainers`
- `$.spec.template.spec.volumes`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 16 | 1 |
| kics | 18 | 4 |
| kubescape | 20 | 7 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.cpu` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seccompProfile` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -23,12 +23,23 @@
       terminationGracePeriodSeconds: 150
       serviceAccountName: default
-      securityContext: {}
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10001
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
+          runAsUser: 10001
+          seccompProfile:
+            type: RuntimeDefault
         image: docker.io/acryldata/datahub-actions:v0.1.0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         ports:
         - name: http
@@ -80,6 +91,20 @@
         resources:
           limits:
+            cpu: 500m
             memory: 512Mi
           requests:
             cpu: 300m
             memory: 256Mi
+        livenessProbe:
+          httpGet:
+            path: /health
+            port: 9093
+          initialDelaySeconds: 15
+          periodSeconds: 60
+        readinessProbe:
+          httpGet:
+            path: /health
+            port: 9093
+          initialDelaySeconds: 10
+          periodSeconds: 30
+      automountServiceAccountToken: false
```

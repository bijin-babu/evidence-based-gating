# case_100 · Deployment `my-datahub-acryl-datahub-actions`
*px_large2_chain_secpatch · proposed repair from px_large2_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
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

**Skipped – proposed by the LLM but NOT applied (9):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.annotations`
- `$.spec.template.spec.containers[0].env.length`
- `$.spec.template.spec.containers[0].volumeMounts`
- `$.spec.template.spec.hostIPC`
- `$.spec.template.spec.hostNetwork`
- `$.spec.template.spec.hostPID`
- `$.spec.template.spec.shareProcessNamespace`
- `$.spec.template.spec.volumes`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 16 | 2 |
| kics | 18 | 5 |
| kubescape | 20 | 9 |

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
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.sysctls` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -23,12 +23,22 @@
       terminationGracePeriodSeconds: 150
       serviceAccountName: default
-      securityContext: {}
+      securityContext:
+        sysctls: []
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
         image: docker.io/acryldata/datahub-actions:v0.1.0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         ports:
         - name: http
@@ -80,6 +90,20 @@
         resources:
           limits:
+            cpu: 500m
             memory: 512Mi
           requests:
             cpu: 300m
             memory: 256Mi
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 9093
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 9093
+          initialDelaySeconds: 30
+          periodSeconds: 10
+      automountServiceAccountToken: false
```

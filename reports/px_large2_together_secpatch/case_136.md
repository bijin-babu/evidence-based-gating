# case_136 · Pod `my-airbyte-airbyte-bootloader`
*px_large2_together_secpatch · proposed repair from px_large2_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container airbyte-bootloader-container: securityContext
- container airbyte-bootloader-container: resources
- container airbyte-bootloader-container: livenessProbe
- container airbyte-bootloader-container: readinessProbe
- container airbyte-bootloader-container: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (12):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.automountServiceAccountToken`
- `$.spec.containers[0].env[5].name`
- `$.spec.containers[0].env[5].valueFrom.configMapKeyRef`
- `$.spec.containers[0].env[5].valueFrom.secretKeyRef`
- `$.spec.containers[0].env[6].name`
- `$.spec.containers[0].env[6].valueFrom.secretKeyRef.key`
- `$.spec.containers[0].env[7].name`
- `$.spec.containers[0].env[7].valueFrom.configMapKeyRef`
- `$.spec.containers[0].env[7].valueFrom.secretKeyRef`
- `$.spec.containers[0].volumeMounts`
- `$.spec.volumes`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 14 | 2 |
| kics | 16 | 5 |
| kubescape | 22 | 9 |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.containers[0].livenessProbe` | security setting |
| `$.spec.containers[0].readinessProbe` | security setting |
| `$.spec.containers[0].resources.limits.cpu` | security setting |
| `$.spec.containers[0].resources.limits.memory` | security setting |
| `$.spec.containers[0].resources.requests.cpu` | security setting |
| `$.spec.containers[0].resources.requests.memory` | security setting |
| `$.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.containers[0].securityContext.runAsGroup` | security setting |
| `$.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.securityContext.fsGroup` | security setting |
| `$.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -12,4 +12,5 @@
     helm.sh/hook: pre-install,pre-upgrade
     helm.sh/hook-weight: '0'
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
 spec:
   serviceAccountName: airbyte-admin
@@ -18,5 +19,5 @@
   - name: airbyte-bootloader-container
     image: airbyte/bootloader:0.64.4
-    imagePullPolicy: IfNotPresent
+    imagePullPolicy: Always
     env:
     - name: AIRBYTE_VERSION
@@ -61,6 +62,10 @@
           key: DATABASE_URL
     resources:
-      limits: {}
-      requests: {}
+      limits:
+        cpu: 500m
+        memory: 512Mi
+      requests:
+        cpu: 250m
+        memory: 256Mi
     securityContext:
       allowPrivilegeEscalation: false
@@ -68,10 +73,23 @@
         drop:
         - ALL
-      readOnlyRootFilesystem: false
-      runAsGroup: 1000
+      readOnlyRootFilesystem: true
+      runAsGroup: 10000
       runAsNonRoot: true
-      runAsUser: 1000
+      runAsUser: 10000
       seccompProfile:
         type: RuntimeDefault
+    livenessProbe:
+      httpGet:
+        path: /healthz
+        port: 8080
+      initialDelaySeconds: 15
+      periodSeconds: 20
+    readinessProbe:
+      httpGet:
+        path: /healthz
+        port: 8080
+      initialDelaySeconds: 5
+      periodSeconds: 10
   securityContext:
-    fsGroup: 1000
+    fsGroup: 10000
+    runAsUser: 10000
```

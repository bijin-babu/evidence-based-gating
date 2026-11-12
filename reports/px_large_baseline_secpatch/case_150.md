# case_150 · DaemonSet `kubeshark-worker-daemon-set`
*px_large_baseline_secpatch · proposed repair from px_large_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container sniffer: securityContext
- container tracer: securityContext
- container tracer: livenessProbe
- container tracer: readinessProbe

**Skipped – proposed by the LLM but NOT applied (5):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers[0].image`
- `$.spec.template.spec.containers[1].image`

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities.add.length` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities.add[2]` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities.add[3]` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[1].livenessProbe` | security setting |
| `$.spec.template.spec.containers[1].readinessProbe` | security setting |
| `$.spec.template.spec.containers[1].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[1].securityContext.capabilities.add.length` | security setting |
| `$.spec.template.spec.containers[1].securityContext.capabilities.add[0]` | security setting |
| `$.spec.template.spec.containers[1].securityContext.capabilities.add[1]` | security setting |
| `$.spec.template.spec.containers[1].securityContext.capabilities.add[2]` | security setting |
| `$.spec.template.spec.containers[1].securityContext.capabilities.add[3]` | security setting |
| `$.spec.template.spec.containers[1].securityContext.capabilities.add[4]` | security setting |
| `$.spec.template.spec.containers[1].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[1].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[1].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -89,9 +89,12 @@
             - NET_RAW
             - NET_ADMIN
-            - SYS_ADMIN
             - SYS_PTRACE
             - DAC_OVERRIDE
             drop:
             - ALL
+          allowPrivilegeEscalation: false
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
         readinessProbe:
           periodSeconds: 1
@@ -150,5 +153,4 @@
           capabilities:
             add:
-            - SYS_ADMIN
             - SYS_PTRACE
             - SYS_RESOURCE
@@ -158,4 +160,8 @@
             drop:
             - ALL
+          allowPrivilegeEscalation: false
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
         volumeMounts:
         - mountPath: /hostproc
@@ -170,4 +176,18 @@
           name: os-release
           readOnly: true
+        livenessProbe:
+          failureThreshold: 3
+          initialDelaySeconds: 5
+          periodSeconds: 1
+          successThreshold: 1
+          tcpSocket:
+            port: 30001
+        readinessProbe:
+          failureThreshold: 3
+          initialDelaySeconds: 5
+          periodSeconds: 1
+          successThreshold: 1
+          tcpSocket:
+            port: 30001
       dnsPolicy: ClusterFirstWithHostNet
       hostNetwork: true
@@ -204,2 +224,7 @@
         emptyDir:
           sizeLimit: 5000Mi
+      securityContext:
+        runAsUser: 1000
+        runAsNonRoot: true
+        seccompProfile:
+          type: RuntimeDefault
```

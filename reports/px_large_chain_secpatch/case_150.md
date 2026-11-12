# case_150 · DaemonSet `kubeshark-worker-daemon-set`
*px_large_chain_secpatch · proposed repair from px_large_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod hostNetwork = false
- container sniffer: securityContext
- container tracer: securityContext
- container tracer: livenessProbe
- container tracer: readinessProbe

**Skipped – proposed by the LLM but NOT applied (10):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.metadata.name`
- `$.spec.template.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers[0].image`
- `$.spec.template.spec.containers[1].image`
- `$.spec.template.spec.volumes[0].hostPath.type`
- `$.spec.template.spec.volumes[1].hostPath.type`
- `$.spec.template.spec.volumes[2].hostPath.type`
- `$.spec.template.spec.volumes[3].hostPath.type`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 15 | 1 |
| kics | 20 | 8 |
| kubescape | 21 | 9 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities.add` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[1].livenessProbe` | security setting |
| `$.spec.template.spec.containers[1].readinessProbe` | security setting |
| `$.spec.template.spec.containers[1].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[1].securityContext.capabilities.add` | security setting |
| `$.spec.template.spec.containers[1].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[1].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[1].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.hostNetwork` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -85,13 +85,11 @@
             memory: 50Mi
         securityContext:
+          allowPrivilegeEscalation: false
           capabilities:
-            add:
-            - NET_RAW
-            - NET_ADMIN
-            - SYS_ADMIN
-            - SYS_PTRACE
-            - DAC_OVERRIDE
             drop:
             - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
         readinessProbe:
           periodSeconds: 1
@@ -148,14 +146,11 @@
             memory: 50Mi
         securityContext:
+          allowPrivilegeEscalation: false
           capabilities:
-            add:
-            - SYS_ADMIN
-            - SYS_PTRACE
-            - SYS_RESOURCE
-            - IPC_LOCK
-            - NET_RAW
-            - NET_ADMIN
             drop:
             - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /hostproc
@@ -170,6 +165,20 @@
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
-      hostNetwork: true
+      hostNetwork: false
       serviceAccountName: my-kubeshark-service-account
       terminationGracePeriodSeconds: 0
@@ -204,2 +213,10 @@
         emptyDir:
           sizeLimit: 5000Mi
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+        sysctls:
+        - name: kernel.msgmax
+          value: '65536'
```

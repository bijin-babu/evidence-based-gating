# case_059 · DaemonSet `aws-node`
*px_large2_chain_secpatch · proposed repair from px_large2_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod hostNetwork = false
- container aws-node: securityContext
- container aws-node: resources
- container aws-eks-nodeagent: securityContext
- container aws-eks-nodeagent: resources
- container aws-eks-nodeagent: livenessProbe
- container aws-eks-nodeagent: readinessProbe
- container aws-vpc-cni-init: securityContext
- container aws-vpc-cni-init: resources

**Skipped – proposed by the LLM but NOT applied (24):** review these by hand if they are needed

- `$.metadata.labels.helm.sh/chart`
- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers[0].env[24].valueFrom.fieldRef.apiVersion`
- `$.spec.template.spec.containers[0].env[25].valueFrom.fieldRef.apiVersion`
- `$.spec.template.spec.containers[0].image`
- `$.spec.template.spec.containers[0].volumeMounts[0].readOnly`
- `$.spec.template.spec.containers[0].volumeMounts[1].readOnly`
- `$.spec.template.spec.containers[0].volumeMounts[2].readOnly`
- `$.spec.template.spec.containers[0].volumeMounts[3].readOnly`
- `$.spec.template.spec.containers[0].volumeMounts[4].readOnly`
- `$.spec.template.spec.containers[1].env[0].valueFrom.fieldRef.apiVersion`
- `$.spec.template.spec.containers[1].image`
- `$.spec.template.spec.containers[1].volumeMounts[0].readOnly`
- `$.spec.template.spec.containers[1].volumeMounts[1].readOnly`
- `$.spec.template.spec.containers[1].volumeMounts[2].readOnly`
- `$.spec.template.spec.containers[1].volumeMounts[3].readOnly`
- `$.spec.template.spec.initContainers[0].image`
- `$.spec.template.spec.initContainers[0].volumeMounts[0].readOnly`
- `$.spec.template.spec.volumes[0].hostPath.type`
- `$.spec.template.spec.volumes[1].hostPath.type`
- `$.spec.template.spec.volumes[2].hostPath.type`
- `$.spec.template.updateStrategy`
- `$.spec.updateStrategy`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 20 | 1 |
| kics | 26 | 7 |
| kubescape | 28 | 9 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests.memory` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities.add` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities.drop` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[1].livenessProbe` | security setting |
| `$.spec.template.spec.containers[1].readinessProbe` | security setting |
| `$.spec.template.spec.containers[1].resources.limits` | security setting |
| `$.spec.template.spec.containers[1].resources.requests.memory` | security setting |
| `$.spec.template.spec.containers[1].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[1].securityContext.capabilities.add` | security setting |
| `$.spec.template.spec.containers[1].securityContext.capabilities.drop` | security setting |
| `$.spec.template.spec.containers[1].securityContext.privileged` | security setting |
| `$.spec.template.spec.containers[1].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[1].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[1].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.hostNetwork` | security setting |
| `$.spec.template.spec.initContainers[0].resources.limits` | security setting |
| `$.spec.template.spec.initContainers[0].resources.requests.memory` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.privileged` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -29,5 +29,5 @@
       priorityClassName: system-node-critical
       serviceAccountName: aws-node
-      hostNetwork: true
+      hostNetwork: false
       initContainers:
       - name: aws-vpc-cni-init
@@ -39,8 +39,19 @@
           value: 'false'
         securityContext:
-          privileged: true
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          privileged: false
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
         resources:
+          limits:
+            cpu: 100m
+            memory: 200Mi
           requests:
             cpu: 25m
+            memory: 100Mi
         volumeMounts:
         - mountPath: /host/opt/cni/bin
@@ -49,5 +60,9 @@
       tolerations:
       - operator: Exists
-      securityContext: {}
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       containers:
       - name: aws-node
@@ -134,11 +149,18 @@
               fieldPath: metadata.name
         resources:
+          limits:
+            cpu: 100m
+            memory: 200Mi
           requests:
             cpu: 25m
+            memory: 100Mi
         securityContext:
+          allowPrivilegeEscalation: false
           capabilities:
-            add:
-            - NET_ADMIN
-            - NET_RAW
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /host/opt/cni/bin
@@ -170,11 +192,18 @@
         - --conntrack-cache-cleanup-period=300
         resources:
+          limits:
+            cpu: 100m
+            memory: 200Mi
           requests:
             cpu: 25m
+            memory: 100Mi
         securityContext:
+          allowPrivilegeEscalation: false
           capabilities:
-            add:
-            - NET_ADMIN
-          privileged: true
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /host/opt/cni/bin
@@ -186,4 +215,22 @@
         - mountPath: /var/run/aws-node
           name: run-dir
+        livenessProbe:
+          exec:
+            command:
+            - /app/grpc-health-probe
+            - -addr=:50051
+            - -connect-timeout=5s
+            - -rpc-timeout=5s
+          initialDelaySeconds: 60
+          timeoutSeconds: 10
+        readinessProbe:
+          exec:
+            command:
+            - /app/grpc-health-probe
+            - -addr=:50051
+            - -connect-timeout=5s
+            - -rpc-timeout=5s
+          initialDelaySeconds: 1
+          timeoutSeconds: 10
       volumes:
       - name: bpf-pin-path
```

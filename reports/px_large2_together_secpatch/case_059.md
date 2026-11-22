# case_059 · DaemonSet `aws-node`
*px_large2_together_secpatch · proposed repair from px_large2_together_secpatch/*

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
- container aws-node: imagePullPolicy
- container aws-eks-nodeagent: securityContext
- container aws-eks-nodeagent: resources
- container aws-eks-nodeagent: livenessProbe
- container aws-eks-nodeagent: readinessProbe
- container aws-eks-nodeagent: imagePullPolicy
- container aws-vpc-cni-init: securityContext
- container aws-vpc-cni-init: resources
- container aws-vpc-cni-init: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (6):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers[1].volumeMounts[1].readOnly`
- `$.spec.template.spec.volumes[0].hostPath.type`
- `$.spec.template.spec.volumes[1].hostPath.type`
- `$.spec.template.spec.volumes[2].hostPath.type`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 20 | 1 |
| kics | 26 | 7 |
| kubescape | 28 | 9 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests.memory` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities.add` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities.drop` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seccompProfile` | security setting |
| `$.spec.template.spec.containers[1].imagePullPolicy` | security setting |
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
| `$.spec.template.spec.containers[1].securityContext.seccompProfile` | security setting |
| `$.spec.template.spec.hostNetwork` | security setting |
| `$.spec.template.spec.initContainers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[0].resources.limits` | security setting |
| `$.spec.template.spec.initContainers[0].resources.requests.memory` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.privileged` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.seccompProfile` | security setting |
| `$.spec.template.spec.securityContext.fsGroup` | security setting |
| `$.spec.template.spec.securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -26,8 +26,10 @@
         app.kubernetes.io/instance: my-aws-vpc-cni
         k8s-app: aws-node
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       priorityClassName: system-node-critical
       serviceAccountName: aws-node
-      hostNetwork: true
+      hostNetwork: false
       initContainers:
       - name: aws-vpc-cni-init
@@ -39,15 +41,32 @@
           value: 'false'
         securityContext:
-          privileged: true
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+          seccompProfile:
+            type: RuntimeDefault
         resources:
+          limits:
+            cpu: 100m
+            memory: 100Mi
           requests:
             cpu: 25m
+            memory: 50Mi
         volumeMounts:
         - mountPath: /host/opt/cni/bin
           name: cni-bin-dir
+        imagePullPolicy: Always
       terminationGracePeriodSeconds: 10
       tolerations:
       - operator: Exists
-      securityContext: {}
+      securityContext:
+        fsGroup: 2000
+        runAsGroup: 3000
+        runAsNonRoot: true
+        runAsUser: 10000
       containers:
       - name: aws-node
@@ -134,11 +153,20 @@
               fieldPath: metadata.name
         resources:
+          limits:
+            cpu: 100m
+            memory: 100Mi
           requests:
             cpu: 25m
+            memory: 50Mi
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
+          seccompProfile:
+            type: RuntimeDefault
         volumeMounts:
         - mountPath: /host/opt/cni/bin
@@ -152,4 +180,5 @@
         - mountPath: /run/xtables.lock
           name: xtables-lock
+        imagePullPolicy: Always
       - name: aws-eks-nodeagent
         image: 602401143452.dkr.ecr.us-west-2.amazonaws.com/amazon/aws-network-policy-agent:v1.1.2
@@ -170,11 +199,20 @@
         - --conntrack-cache-cleanup-period=300
         resources:
+          limits:
+            cpu: 100m
+            memory: 100Mi
           requests:
             cpu: 25m
+            memory: 50Mi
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
+          seccompProfile:
+            type: RuntimeDefault
         volumeMounts:
         - mountPath: /host/opt/cni/bin
@@ -186,4 +224,23 @@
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
+        imagePullPolicy: Always
       volumes:
       - name: bpf-pin-path
```

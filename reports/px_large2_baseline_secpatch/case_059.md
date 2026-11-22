# case_059 · DaemonSet `aws-node`
*px_large2_baseline_secpatch · proposed repair from px_large2_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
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

**Skipped – proposed by the LLM but NOT applied (1):** review these by hand if they are needed

- `$.metadata.namespace`

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests.memory` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities.drop` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[1].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[1].livenessProbe` | security setting |
| `$.spec.template.spec.containers[1].readinessProbe` | security setting |
| `$.spec.template.spec.containers[1].resources.limits` | security setting |
| `$.spec.template.spec.containers[1].resources.requests.memory` | security setting |
| `$.spec.template.spec.containers[1].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[1].securityContext.capabilities.drop` | security setting |
| `$.spec.template.spec.containers[1].securityContext.privileged` | security setting |
| `$.spec.template.spec.containers[1].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[1].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[1].securityContext.runAsUser` | security setting |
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
@@ -39,15 +39,31 @@
           value: 'false'
         securityContext:
-          privileged: true
+          capabilities:
+            drop:
+            - ALL
+          allowPrivilegeEscalation: false
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
+          privileged: false
         resources:
           requests:
             cpu: 25m
+            memory: 100Mi
+          limits:
+            cpu: 100m
+            memory: 200Mi
         volumeMounts:
         - mountPath: /host/opt/cni/bin
           name: cni-bin-dir
+        imagePullPolicy: Always
       terminationGracePeriodSeconds: 10
       tolerations:
       - operator: Exists
-      securityContext: {}
+      securityContext:
+        runAsUser: 1000
+        runAsNonRoot: true
+        seccompProfile:
+          type: RuntimeDefault
       containers:
       - name: aws-node
@@ -136,4 +152,8 @@
           requests:
             cpu: 25m
+            memory: 100Mi
+          limits:
+            cpu: 100m
+            memory: 200Mi
         securityContext:
           capabilities:
@@ -141,4 +161,10 @@
             - NET_ADMIN
             - NET_RAW
+            drop:
+            - ALL
+          allowPrivilegeEscalation: false
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
         volumeMounts:
         - mountPath: /host/opt/cni/bin
@@ -152,4 +178,5 @@
         - mountPath: /run/xtables.lock
           name: xtables-lock
+        imagePullPolicy: Always
       - name: aws-eks-nodeagent
         image: 602401143452.dkr.ecr.us-west-2.amazonaws.com/amazon/aws-network-policy-agent:v1.1.2
@@ -172,9 +199,19 @@
           requests:
             cpu: 25m
+            memory: 100Mi
+          limits:
+            cpu: 100m
+            memory: 200Mi
         securityContext:
           capabilities:
             add:
             - NET_ADMIN
-          privileged: true
+            drop:
+            - ALL
+          allowPrivilegeEscalation: false
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
+          privileged: false
         volumeMounts:
         - mountPath: /host/opt/cni/bin
@@ -186,4 +223,23 @@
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

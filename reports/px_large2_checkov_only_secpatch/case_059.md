# case_059 · DaemonSet `aws-node`
*px_large2_checkov_only_secpatch · proposed repair from px_large2_checkov_only_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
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
- container aws-vpc-cni-init: securityContext
- container aws-vpc-cni-init: resources

**Skipped – proposed by the LLM but NOT applied (4):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers[1].image`
- `$.spec.template.spec.initContainers[0].image`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 20 | 2 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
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
@@ -39,8 +39,20 @@
           value: 'false'
         securityContext:
-          privileged: true
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+            - NET_RAW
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
@@ -49,5 +61,9 @@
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
@@ -134,11 +150,19 @@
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
+            drop:
+            - ALL
             - NET_RAW
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /host/opt/cni/bin
@@ -152,4 +176,5 @@
         - mountPath: /run/xtables.lock
           name: xtables-lock
+        imagePullPolicy: Always
       - name: aws-eks-nodeagent
         image: 602401143452.dkr.ecr.us-west-2.amazonaws.com/amazon/aws-network-policy-agent:v1.1.2
@@ -170,11 +195,20 @@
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
+            - NET_RAW
+          privileged: false
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /host/opt/cni/bin
@@ -186,4 +220,20 @@
         - mountPath: /var/run/aws-node
           name: run-dir
+        livenessProbe:
+          exec:
+            command:
+            - /bin/sh
+            - -c
+            - ls /var/log/aws-routed-eni
+          initialDelaySeconds: 10
+          timeoutSeconds: 5
+        readinessProbe:
+          exec:
+            command:
+            - /bin/sh
+            - -c
+            - ls /var/log/aws-routed-eni
+          initialDelaySeconds: 10
+          timeoutSeconds: 5
       volumes:
       - name: bpf-pin-path
```

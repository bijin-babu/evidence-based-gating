# case_028 · DaemonSet `my-dragonfly-client`
*px_large_checkov_only_secpatch · proposed repair from px_large_checkov_only_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- pod hostNetwork = false
- pod hostPID = false
- pod hostIPC = false
- container client: securityContext
- container client: resources
- container client: imagePullPolicy
- container wait-for-scheduler: securityContext
- container wait-for-scheduler: resources
- container wait-for-scheduler: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (2):** review these by hand if they are needed

- `$.metadata.annotations`
- `$.metadata.namespace`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 22 | 1 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.requests.cpu` | security setting |
| `$.spec.template.spec.containers[0].resources.requests.memory` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.hostIPC` | security setting |
| `$.spec.template.spec.hostNetwork` | security setting |
| `$.spec.template.spec.hostPID` | security setting |
| `$.spec.template.spec.initContainers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[0].resources` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -25,13 +25,14 @@
       annotations:
         checksum/config: 61263fdb32df3a747546f6e7aede2f597d4728d947b98411f1ff203167e2bcaf
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
-      hostNetwork: true
+      hostNetwork: false
       dnsPolicy: ClusterFirstWithHostNet
-      hostPID: true
-      hostIPC: true
+      hostPID: false
+      hostIPC: false
       initContainers:
       - name: wait-for-scheduler
         image: docker.io/busybox:latest
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         command:
         - sh
@@ -40,8 +41,23 @@
           my-dragonfly-scheduler.default.svc.cluster.local 8002; do echo waiting for
           scheduler; sleep 2; done;
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+        resources:
+          limits:
+            cpu: 500m
+            memory: 500Mi
+          requests:
+            cpu: 200m
+            memory: 200Mi
       containers:
       - name: client
         image: docker.io/dragonflyoss/client:v0.1.107
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - --log-level=info
@@ -52,6 +68,6 @@
             memory: 4Gi
           requests:
-            cpu: '0'
-            memory: '0'
+            cpu: 500m
+            memory: 500Mi
         env: null
         ports:
@@ -87,4 +103,12 @@
         - mountPath: /var/log/dragonfly/dfdaemon/
           name: logs
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
       volumes:
       - name: config
@@ -97,2 +121,8 @@
       - emptyDir: {}
         name: logs
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+      automountServiceAccountToken: false
```

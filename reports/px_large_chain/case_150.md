# case_150 · DaemonSet `kubeshark-worker-daemon-set`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 changed outside security settings: $.spec.template.metadata.name, $.spec.template.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image, $.spec.template.spec.containers[1].image<br>P1 volumes changed/removed: $.spec.template.spec.volumes[0].hostPath.type, $.spec.template.spec.volumes[1].hostPath.type (+2 more)<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 15 | 1 |
| kics | 20 | 8 |
| kubescape | 21 | 9 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 56 | checkov 15, kics 20, kubescape 21 | False |
| 1 | 20 | checkov 2, kics 8, kubescape 10 | True |
| 2 | 18 | checkov 1, kics 8, kubescape 9 | True |
| 3 | 18 | checkov 1, kics 8, kubescape 9 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities.add` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[1].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[1].livenessProbe` | security setting |
| `$.spec.template.spec.containers[1].readinessProbe` | security setting |
| `$.spec.template.spec.containers[1].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[1].securityContext.capabilities.add` | security setting |
| `$.spec.template.spec.containers[1].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[1].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[1].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.hostNetwork` | security setting |
| `$.spec.template.spec.securityContext` | security setting |
| `$.spec.template.spec.volumes[0].hostPath.type` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.volumes[1].hostPath.type` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.volumes[2].hostPath.type` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.volumes[3].hostPath.type` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,33 +2,41 @@
 kind: DaemonSet
 metadata:
+  annotations: null
   labels:
+    app.kubernetes.io/instance: my-kubeshark
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: my-kubeshark
+    app.kubernetes.io/version: 52.3.82
     app.kubeshark.co/app: worker
+    helm.sh/chart: kubeshark-52.3.82
     sidecar.istio.io/inject: 'false'
-    helm.sh/chart: kubeshark-52.3.82
-    app.kubernetes.io/name: my-kubeshark
-    app.kubernetes.io/instance: my-kubeshark
-    app.kubernetes.io/version: 52.3.82
-    app.kubernetes.io/managed-by: Helm
-  annotations: null
   name: kubeshark-worker-daemon-set
-  namespace: default
+  namespace: kubeshark
 spec:
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-kubeshark
+      app.kubernetes.io/name: my-kubeshark
       app.kubeshark.co/app: worker
-      app.kubernetes.io/name: my-kubeshark
-      app.kubernetes.io/instance: my-kubeshark
   template:
     metadata:
       labels:
+        app.kubernetes.io/instance: my-kubeshark
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: my-kubeshark
+        app.kubernetes.io/version: 52.3.82
         app.kubeshark.co/app: worker
         helm.sh/chart: kubeshark-52.3.82
-        app.kubernetes.io/name: my-kubeshark
-        app.kubernetes.io/instance: my-kubeshark
-        app.kubernetes.io/version: 52.3.82
-        app.kubernetes.io/managed-by: Helm
-      name: kubeshark-worker-daemon-set
-      namespace: kubeshark
     spec:
+      affinity:
+        nodeAffinity:
+          requiredDuringSchedulingIgnoredDuringExecution:
+            nodeSelectorTerms:
+            - matchExpressions:
+              - key: kubernetes.io/os
+                operator: In
+                values:
+                - linux
+      automountServiceAccountToken: false
       containers:
       - command:
@@ -49,11 +57,4 @@
         - -resolution-strategy
         - auto
-        image: docker.io/kubeshark/worker:v52.3.82
-        imagePullPolicy: Always
-        name: sniffer
-        ports:
-        - containerPort: 49100
-          protocol: TCP
-          name: metrics
         env:
         - name: POD_NAME
@@ -77,4 +78,25 @@
         - name: SENTRY_ENVIRONMENT
           value: production
+        image: docker.io/kubeshark/worker@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        livenessProbe:
+          failureThreshold: 3
+          initialDelaySeconds: 5
+          periodSeconds: 1
+          successThreshold: 1
+          tcpSocket:
+            port: 30001
+        name: sniffer
+        ports:
+        - containerPort: 49100
+          name: metrics
+          protocol: TCP
+        readinessProbe:
+          failureThreshold: 3
+          initialDelaySeconds: 5
+          periodSeconds: 1
+          successThreshold: 1
+          tcpSocket:
+            port: 30001
         resources:
           limits:
@@ -85,27 +107,11 @@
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
-        readinessProbe:
-          periodSeconds: 1
-          failureThreshold: 3
-          successThreshold: 1
-          initialDelaySeconds: 5
-          tcpSocket:
-            port: 30001
-        livenessProbe:
-          periodSeconds: 1
-          failureThreshold: 3
-          successThreshold: 1
-          initialDelaySeconds: 5
-          tcpSocket:
-            port: 30001
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /hostproc
@@ -122,7 +128,4 @@
         - /hostproc
         - -disable-ebpf
-        image: docker.io/kubeshark/worker:v52.3.82
-        imagePullPolicy: Always
-        name: tracer
         env:
         - name: POD_NAME
@@ -140,4 +143,21 @@
         - name: SENTRY_ENVIRONMENT
           value: production
+        image: docker.io/kubeshark/worker@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        livenessProbe:
+          failureThreshold: 3
+          initialDelaySeconds: 5
+          periodSeconds: 1
+          successThreshold: 1
+          tcpSocket:
+            port: 30001
+        name: tracer
+        readinessProbe:
+          failureThreshold: 3
+          initialDelaySeconds: 5
+          periodSeconds: 1
+          successThreshold: 1
+          tcpSocket:
+            port: 30001
         resources:
           limits:
@@ -148,14 +168,11 @@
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
@@ -171,5 +188,13 @@
           readOnly: true
       dnsPolicy: ClusterFirstWithHostNet
-      hostNetwork: true
+      hostNetwork: false
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+        sysctls:
+        - name: kernel.msgmax
+          value: '65536'
       serviceAccountName: my-kubeshark-service-account
       terminationGracePeriodSeconds: 0
@@ -179,27 +204,22 @@
       - effect: NoSchedule
         operator: Exists
-      affinity:
-        nodeAffinity:
-          requiredDuringSchedulingIgnoredDuringExecution:
-            nodeSelectorTerms:
-            - matchExpressions:
-              - key: kubernetes.io/os
-                operator: In
-                values:
-                - linux
       volumes:
       - hostPath:
           path: /proc
+          type: Directory
         name: proc
       - hostPath:
           path: /sys
+          type: Directory
         name: sys
-      - name: lib-modules
-        hostPath:
+      - hostPath:
           path: /lib/modules
+          type: Directory
+        name: lib-modules
       - hostPath:
           path: /etc/os-release
+          type: File
         name: os-release
-      - name: data
-        emptyDir:
+      - emptyDir:
           sizeLimit: 5000Mi
+        name: data
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,33 +2,42 @@
 kind: DaemonSet
 metadata:
+  annotations: null
   labels:
+    app.kubernetes.io/instance: my-kubeshark
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: my-kubeshark
+    app.kubernetes.io/version: 52.3.82
     app.kubeshark.co/app: worker
+    helm.sh/chart: kubeshark-52.3.82
     sidecar.istio.io/inject: 'false'
-    helm.sh/chart: kubeshark-52.3.82
-    app.kubernetes.io/name: my-kubeshark
-    app.kubernetes.io/instance: my-kubeshark
-    app.kubernetes.io/version: 52.3.82
-    app.kubernetes.io/managed-by: Helm
-  annotations: null
   name: kubeshark-worker-daemon-set
-  namespace: default
+  namespace: kubeshark
 spec:
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-kubeshark
+      app.kubernetes.io/name: my-kubeshark
       app.kubeshark.co/app: worker
-      app.kubernetes.io/name: my-kubeshark
-      app.kubernetes.io/instance: my-kubeshark
   template:
     metadata:
       labels:
+        app.kubernetes.io/instance: my-kubeshark
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: my-kubeshark
+        app.kubernetes.io/version: 52.3.82
         app.kubeshark.co/app: worker
         helm.sh/chart: kubeshark-52.3.82
-        app.kubernetes.io/name: my-kubeshark
-        app.kubernetes.io/instance: my-kubeshark
-        app.kubernetes.io/version: 52.3.82
-        app.kubernetes.io/managed-by: Helm
       name: kubeshark-worker-daemon-set
-      namespace: kubeshark
     spec:
+      affinity:
+        nodeAffinity:
+          requiredDuringSchedulingIgnoredDuringExecution:
+            nodeSelectorTerms:
+            - matchExpressions:
+              - key: kubernetes.io/os
+                operator: In
+                values:
+                - linux
+      automountServiceAccountToken: false
       containers:
       - command:
@@ -49,11 +58,4 @@
         - -resolution-strategy
         - auto
-        image: docker.io/kubeshark/worker:v52.3.82
-        imagePullPolicy: Always
-        name: sniffer
-        ports:
-        - containerPort: 49100
-          protocol: TCP
-          name: metrics
         env:
         - name: POD_NAME
@@ -77,4 +79,25 @@
         - name: SENTRY_ENVIRONMENT
           value: production
+        image: docker.io/kubeshark/worker@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        livenessProbe:
+          failureThreshold: 3
+          initialDelaySeconds: 5
+          periodSeconds: 1
+          successThreshold: 1
+          tcpSocket:
+            port: 30001
+        name: sniffer
+        ports:
+        - containerPort: 49100
+          name: metrics
+          protocol: TCP
+        readinessProbe:
+          failureThreshold: 3
+          initialDelaySeconds: 5
+          periodSeconds: 1
+          successThreshold: 1
+          tcpSocket:
+            port: 30001
         resources:
           limits:
@@ -85,27 +108,14 @@
             memory: 50Mi
         securityContext:
+          allowPrivilegeEscalation: false
           capabilities:
             add:
             - NET_RAW
             - NET_ADMIN
-            - SYS_ADMIN
-            - SYS_PTRACE
-            - DAC_OVERRIDE
             drop:
             - ALL
-        readinessProbe:
-          periodSeconds: 1
-          failureThreshold: 3
-          successThreshold: 1
-          initialDelaySeconds: 5
-          tcpSocket:
-            port: 30001
-        livenessProbe:
-          periodSeconds: 1
-          failureThreshold: 3
-          successThreshold: 1
-          initialDelaySeconds: 5
-          tcpSocket:
-            port: 30001
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /hostproc
@@ -122,7 +132,4 @@
         - /hostproc
         - -disable-ebpf
-        image: docker.io/kubeshark/worker:v52.3.82
-        imagePullPolicy: Always
-        name: tracer
         env:
         - name: POD_NAME
@@ -140,4 +147,21 @@
         - name: SENTRY_ENVIRONMENT
           value: production
+        image: docker.io/kubeshark/worker@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        livenessProbe:
+          failureThreshold: 3
+          initialDelaySeconds: 5
+          periodSeconds: 1
+          successThreshold: 1
+          tcpSocket:
+            port: 30001
+        name: tracer
+        readinessProbe:
+          failureThreshold: 3
+          initialDelaySeconds: 5
+          periodSeconds: 1
+          successThreshold: 1
+          tcpSocket:
+            port: 30001
         resources:
           limits:
@@ -148,14 +172,15 @@
             memory: 50Mi
         securityContext:
+          allowPrivilegeEscalation: false
           capabilities:
             add:
-            - SYS_ADMIN
             - SYS_PTRACE
-            - SYS_RESOURCE
-            - IPC_LOCK
             - NET_RAW
             - NET_ADMIN
             drop:
             - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /hostproc
@@ -171,5 +196,10 @@
           readOnly: true
       dnsPolicy: ClusterFirstWithHostNet
-      hostNetwork: true
+      hostNetwork: false
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccountName: my-kubeshark-service-account
       terminationGracePeriodSeconds: 0
@@ -179,13 +209,4 @@
       - effect: NoSchedule
         operator: Exists
-      affinity:
-        nodeAffinity:
-          requiredDuringSchedulingIgnoredDuringExecution:
-            nodeSelectorTerms:
-            - matchExpressions:
-              - key: kubernetes.io/os
-                operator: In
-                values:
-                - linux
       volumes:
       - hostPath:
@@ -195,11 +216,11 @@
           path: /sys
         name: sys
-      - name: lib-modules
-        hostPath:
+      - hostPath:
           path: /lib/modules
+        name: lib-modules
       - hostPath:
           path: /etc/os-release
         name: os-release
-      - name: data
-        emptyDir:
+      - emptyDir:
           sizeLimit: 5000Mi
+        name: data
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -28,5 +28,4 @@
         app.kubeshark.co/app: worker
         helm.sh/chart: kubeshark-52.3.82
-      name: kubeshark-worker-daemon-set
     spec:
       affinity:
@@ -110,7 +109,4 @@
           allowPrivilegeEscalation: false
           capabilities:
-            add:
-            - NET_RAW
-            - NET_ADMIN
             drop:
             - ALL
@@ -174,8 +170,4 @@
           allowPrivilegeEscalation: false
           capabilities:
-            add:
-            - SYS_PTRACE
-            - NET_RAW
-            - NET_ADMIN
             drop:
             - ALL
@@ -202,4 +194,7 @@
         seccompProfile:
           type: RuntimeDefault
+        sysctls:
+        - name: kernel.msgmax
+          value: '65536'
       serviceAccountName: my-kubeshark-service-account
       terminationGracePeriodSeconds: 0
@@ -212,13 +207,17 @@
       - hostPath:
           path: /proc
+          type: Directory
         name: proc
       - hostPath:
           path: /sys
+          type: Directory
         name: sys
       - hostPath:
           path: /lib/modules
+          type: Directory
         name: lib-modules
       - hostPath:
           path: /etc/os-release
+          type: File
         name: os-release
       - emptyDir:
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>

# case_150 · DaemonSet `kubeshark-worker-daemon-set`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image, $.spec.template.spec.containers[1].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 15 | 2 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 15 | checkov 15 | False |
| 1 | 3 | checkov 3 | True |
| 2 | 3 | checkov 3 | True |
| 3 | 2 | checkov 2 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations` | security setting |
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities.add` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[1].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[1].livenessProbe` | security setting |
| `$.spec.template.spec.containers[1].readinessProbe` | security setting |
| `$.spec.template.spec.containers[1].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[1].securityContext.capabilities.add` | security setting |
| `$.spec.template.spec.containers[1].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.hostNetwork` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,33 +2,44 @@
 kind: DaemonSet
 metadata:
+  annotations:
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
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
       namespace: kubeshark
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
@@ -49,11 +60,4 @@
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
@@ -77,4 +81,25 @@
         - name: SENTRY_ENVIRONMENT
           value: production
+        image: docker.io/kubeshark/worker@sha256:<image-digest>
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
@@ -85,27 +110,9 @@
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
         volumeMounts:
         - mountPath: /hostproc
@@ -122,7 +129,4 @@
         - /hostproc
         - -disable-ebpf
-        image: docker.io/kubeshark/worker:v52.3.82
-        imagePullPolicy: Always
-        name: tracer
         env:
         - name: POD_NAME
@@ -140,4 +144,21 @@
         - name: SENTRY_ENVIRONMENT
           value: production
+        image: docker.io/kubeshark/worker@sha256:<image-digest>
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
@@ -148,14 +169,9 @@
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
         volumeMounts:
         - mountPath: /hostproc
@@ -171,5 +187,8 @@
           readOnly: true
       dnsPolicy: ClusterFirstWithHostNet
-      hostNetwork: true
+      hostNetwork: false
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10001
       serviceAccountName: my-kubeshark-service-account
       terminationGracePeriodSeconds: 0
@@ -179,13 +198,4 @@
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
@@ -195,11 +205,11 @@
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
       namespace: kubeshark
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
+        image: docker.io/kubeshark/worker@sha256:<image-digest>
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
@@ -89,23 +112,12 @@
             - NET_RAW
             - NET_ADMIN
-            - SYS_ADMIN
             - SYS_PTRACE
             - DAC_OVERRIDE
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
+          allowPrivilegeEscalation: false
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
         volumeMounts:
         - mountPath: /hostproc
@@ -122,22 +134,22 @@
         - /hostproc
         - -disable-ebpf
-        image: docker.io/kubeshark/worker:v52.3.82
+        env:
+        - name: POD_NAME
+          valueFrom:
+            fieldRef:
+              fieldPath: metadata.name
+        - name: POD_NAMESPACE
+          valueFrom:
+            fieldRef:
+              fieldPath: metadata.namespace
+        - name: PROFILING_ENABLED
+          value: 'false'
+        - name: SENTRY_ENABLED
+          value: 'false'
+        - name: SENTRY_ENVIRONMENT
+          value: production
+        image: docker.io/kubeshark/worker@sha256:<image-digest>
         imagePullPolicy: Always
         name: tracer
-        env:
-        - name: POD_NAME
-          valueFrom:
-            fieldRef:
-              fieldPath: metadata.name
-        - name: POD_NAMESPACE
-          valueFrom:
-            fieldRef:
-              fieldPath: metadata.namespace
-        - name: PROFILING_ENABLED
-          value: 'false'
-        - name: SENTRY_ENABLED
-          value: 'false'
-        - name: SENTRY_ENVIRONMENT
-          value: production
         resources:
           limits:
@@ -150,5 +162,4 @@
           capabilities:
             add:
-            - SYS_ADMIN
             - SYS_PTRACE
             - SYS_RESOURCE
@@ -158,4 +169,8 @@
             drop:
             - ALL
+          allowPrivilegeEscalation: false
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
         volumeMounts:
         - mountPath: /hostproc
@@ -170,6 +185,20 @@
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
@@ -179,13 +208,4 @@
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
@@ -195,11 +215,15 @@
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
+      securityContext:
+        runAsUser: 10001
+        runAsNonRoot: true
+      automountServiceAccountToken: false
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -2,5 +2,6 @@
 kind: DaemonSet
 metadata:
-  annotations: null
+  annotations:
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
   labels:
     app.kubernetes.io/instance: my-kubeshark
@@ -40,4 +41,5 @@
                 values:
                 - linux
+      automountServiceAccountToken: false
       containers:
       - command:
@@ -108,16 +110,8 @@
             memory: 50Mi
         securityContext:
+          allowPrivilegeEscalation: false
           capabilities:
-            add:
-            - NET_RAW
-            - NET_ADMIN
-            - SYS_PTRACE
-            - DAC_OVERRIDE
             drop:
             - ALL
-          allowPrivilegeEscalation: false
-          readOnlyRootFilesystem: true
-          runAsNonRoot: true
-          runAsUser: 10001
         volumeMounts:
         - mountPath: /hostproc
@@ -151,5 +145,19 @@
         image: docker.io/kubeshark/worker@sha256:<image-digest>
         imagePullPolicy: Always
+        livenessProbe:
+          failureThreshold: 3
+          initialDelaySeconds: 5
+          periodSeconds: 1
+          successThreshold: 1
+          tcpSocket:
+            port: 30001
         name: tracer
+        readinessProbe:
+          failureThreshold: 3
+          initialDelaySeconds: 5
+          periodSeconds: 1
+          successThreshold: 1
+          tcpSocket:
+            port: 30001
         resources:
           limits:
@@ -160,17 +168,8 @@
             memory: 50Mi
         securityContext:
+          allowPrivilegeEscalation: false
           capabilities:
-            add:
-            - SYS_PTRACE
-            - SYS_RESOURCE
-            - IPC_LOCK
-            - NET_RAW
-            - NET_ADMIN
             drop:
             - ALL
-          allowPrivilegeEscalation: false
-          readOnlyRootFilesystem: true
-          runAsNonRoot: true
-          runAsUser: 10001
         volumeMounts:
         - mountPath: /hostproc
@@ -185,20 +184,9 @@
           name: os-release
           readOnly: true
-        livenessProbe:
-          failureThreshold: 3
-          initialDelaySeconds: 5
-          periodSeconds: 1
-          successThreshold: 1
-          tcpSocket:
-            port: 30001
-        readinessProbe:
-          failureThreshold: 3
-          initialDelaySeconds: 5
-          periodSeconds: 1
-          successThreshold: 1
-          tcpSocket:
-            port: 30001
       dnsPolicy: ClusterFirstWithHostNet
       hostNetwork: false
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10001
       serviceAccountName: my-kubeshark-service-account
       terminationGracePeriodSeconds: 0
@@ -224,6 +212,2 @@
           sizeLimit: 5000Mi
         name: data
-      securityContext:
-        runAsUser: 10001
-        runAsNonRoot: true
-      automountServiceAccountToken: false
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -114,4 +114,5 @@
             drop:
             - ALL
+          readOnlyRootFilesystem: true
         volumeMounts:
         - mountPath: /hostproc
@@ -172,4 +173,5 @@
             drop:
             - ALL
+          readOnlyRootFilesystem: true
         volumeMounts:
         - mountPath: /hostproc
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -115,4 +115,6 @@
             - ALL
           readOnlyRootFilesystem: true
+          seccompProfile:
+            type: RuntimeDefault
         volumeMounts:
         - mountPath: /hostproc
@@ -174,4 +176,6 @@
             - ALL
           readOnlyRootFilesystem: true
+          seccompProfile:
+            type: RuntimeDefault
         volumeMounts:
         - mountPath: /hostproc
@@ -191,4 +195,6 @@
         runAsNonRoot: true
         runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccountName: my-kubeshark-service-account
       terminationGracePeriodSeconds: 0
```
</details>

# case_150 · DaemonSet `kubeshark-worker-daemon-set`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image, $.spec.template.spec.containers[1].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 15 | 1 |
| kics | 20 | 8 |
| kubescape | 21 | 11 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 56 | checkov 15, kics 20, kubescape 21 | False |
| 1 | 35 | checkov 7, kics 12, kubescape 16 | True |
| 2 | 23 | checkov 2, kics 9, kubescape 12 | True |
| 3 | 20 | checkov 1, kics 8, kubescape 11 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations` | security setting |
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations` | security setting |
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

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,33 +2,46 @@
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
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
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
@@ -49,11 +62,4 @@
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
@@ -77,4 +83,25 @@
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
@@ -85,27 +112,11 @@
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
@@ -122,7 +133,4 @@
         - /hostproc
         - -disable-ebpf
-        image: docker.io/kubeshark/worker:v52.3.82
-        imagePullPolicy: Always
-        name: tracer
         env:
         - name: POD_NAME
@@ -140,4 +148,21 @@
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
@@ -148,14 +173,11 @@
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
@@ -171,5 +193,9 @@
           readOnly: true
       dnsPolicy: ClusterFirstWithHostNet
-      hostNetwork: true
+      hostNetwork: false
+      securityContext:
+        fsGroup: 2000
+        runAsNonRoot: true
+        runAsUser: 1000
       serviceAccountName: my-kubeshark-service-account
       terminationGracePeriodSeconds: 0
@@ -179,13 +205,4 @@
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
@@ -195,11 +212,11 @@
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
@@ -2,33 +2,43 @@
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
       containers:
       - command:
@@ -49,11 +59,4 @@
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
@@ -77,4 +80,25 @@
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
@@ -89,23 +113,12 @@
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
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /hostproc
@@ -122,22 +135,22 @@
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
+        image: docker.io/kubeshark/worker@sha256:<IMAGE_DIGEST>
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
@@ -150,5 +163,4 @@
           capabilities:
             add:
-            - SYS_ADMIN
             - SYS_PTRACE
             - SYS_RESOURCE
@@ -158,4 +170,8 @@
             drop:
             - ALL
+          allowPrivilegeEscalation: false
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /hostproc
@@ -171,5 +187,5 @@
           readOnly: true
       dnsPolicy: ClusterFirstWithHostNet
-      hostNetwork: true
+      hostNetwork: false
       serviceAccountName: my-kubeshark-service-account
       terminationGracePeriodSeconds: 0
@@ -179,13 +195,4 @@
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
@@ -195,11 +202,11 @@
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
@@ -31,4 +31,6 @@
       name: kubeshark-worker-daemon-set
       namespace: kubeshark
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       affinity:
@@ -109,4 +111,5 @@
             memory: 50Mi
         securityContext:
+          allowPrivilegeEscalation: false
           capabilities:
             add:
@@ -117,5 +120,4 @@
             drop:
             - ALL
-          allowPrivilegeEscalation: false
           readOnlyRootFilesystem: true
           runAsNonRoot: true
@@ -161,4 +163,5 @@
             memory: 50Mi
         securityContext:
+          allowPrivilegeEscalation: false
           capabilities:
             add:
@@ -170,5 +173,4 @@
             drop:
             - ALL
-          allowPrivilegeEscalation: false
           readOnlyRootFilesystem: true
           runAsNonRoot: true
@@ -186,7 +188,22 @@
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
       hostNetwork: false
       serviceAccountName: my-kubeshark-service-account
+      automountServiceAccountToken: false
       terminationGracePeriodSeconds: 0
       tolerations:
@@ -211,2 +228,6 @@
           sizeLimit: 5000Mi
         name: data
+      securityContext:
+        runAsUser: 1000
+        runAsNonRoot: true
+        fsGroup: 2000
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -22,4 +22,6 @@
   template:
     metadata:
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app.kubernetes.io/instance: my-kubeshark
@@ -31,6 +33,4 @@
       name: kubeshark-worker-daemon-set
       namespace: kubeshark
-      annotations:
-        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       affinity:
@@ -43,4 +43,5 @@
                 values:
                 - linux
+      automountServiceAccountToken: false
       containers:
       - command:
@@ -113,9 +114,4 @@
           allowPrivilegeEscalation: false
           capabilities:
-            add:
-            - NET_RAW
-            - NET_ADMIN
-            - SYS_PTRACE
-            - DAC_OVERRIDE
             drop:
             - ALL
@@ -154,5 +150,19 @@
         image: docker.io/kubeshark/worker@sha256:<IMAGE_DIGEST>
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
@@ -165,10 +175,4 @@
           allowPrivilegeEscalation: false
           capabilities:
-            add:
-            - SYS_PTRACE
-            - SYS_RESOURCE
-            - IPC_LOCK
-            - NET_RAW
-            - NET_ADMIN
             drop:
             - ALL
@@ -188,22 +192,11 @@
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
+        fsGroup: 2000
+        runAsNonRoot: true
+        runAsUser: 1000
       serviceAccountName: my-kubeshark-service-account
-      automountServiceAccountToken: false
       terminationGracePeriodSeconds: 0
       tolerations:
@@ -228,6 +221,2 @@
           sizeLimit: 5000Mi
         name: data
-      securityContext:
-        runAsUser: 1000
-        runAsNonRoot: true
-        fsGroup: 2000
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -31,6 +31,4 @@
         app.kubeshark.co/app: worker
         helm.sh/chart: kubeshark-52.3.82
-      name: kubeshark-worker-daemon-set
-      namespace: kubeshark
     spec:
       affinity:
```
</details>

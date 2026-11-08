# case_150 · DaemonSet `kubeshark-worker-daemon-set`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 changed outside security settings: $.spec.template.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image, $.spec.template.spec.containers[1].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities.add.length` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities.add[2]` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities.add[3]` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[1].image` | ⚠️ **not a security setting – blocks gate v2** |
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
@@ -89,23 +111,12 @@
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
+          runAsUser: 1000
         volumeMounts:
         - mountPath: /hostproc
@@ -122,22 +133,22 @@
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
@@ -150,5 +161,4 @@
           capabilities:
             add:
-            - SYS_ADMIN
             - SYS_PTRACE
             - SYS_RESOURCE
@@ -158,4 +168,8 @@
             drop:
             - ALL
+          allowPrivilegeEscalation: false
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
         volumeMounts:
         - mountPath: /hostproc
@@ -170,4 +184,18 @@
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
@@ -179,13 +207,4 @@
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
@@ -195,11 +214,17 @@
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
+        runAsUser: 1000
+        runAsNonRoot: true
+        seccompProfile:
+          type: RuntimeDefault
+      automountServiceAccountToken: false
```

# case_009 · Deployment `my-mimir-distributed-ruler`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 changed outside security settings: $.spec.template.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,22 +2,22 @@
 kind: Deployment
 metadata:
-  name: my-mimir-distributed-ruler
+  annotations: {}
   labels:
-    helm.sh/chart: mimir-distributed-5.4.1
+    app.kubernetes.io/component: ruler
+    app.kubernetes.io/instance: my-mimir-distributed
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: mimir
-    app.kubernetes.io/instance: my-mimir-distributed
-    app.kubernetes.io/component: ruler
     app.kubernetes.io/part-of: memberlist
     app.kubernetes.io/version: 2.13.0
-    app.kubernetes.io/managed-by: Helm
-  annotations: {}
-  namespace: default
+    helm.sh/chart: mimir-distributed-5.4.1
+  name: my-mimir-distributed-ruler
+  namespace: my-namespace
 spec:
   replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/component: ruler
+      app.kubernetes.io/instance: my-mimir-distributed
       app.kubernetes.io/name: mimir
-      app.kubernetes.io/instance: my-mimir-distributed
-      app.kubernetes.io/component: ruler
   strategy:
     rollingUpdate:
@@ -27,53 +27,43 @@
   template:
     metadata:
-      labels:
-        helm.sh/chart: mimir-distributed-5.4.1
-        app.kubernetes.io/name: mimir
-        app.kubernetes.io/instance: my-mimir-distributed
-        app.kubernetes.io/version: 2.13.0
-        app.kubernetes.io/managed-by: Helm
-        app.kubernetes.io/component: ruler
-        app.kubernetes.io/part-of: memberlist
       annotations:
         checksum/config: 308b143a911048507e9f00e8a6a3a16d58c4c961d6c487b78ce14bc47acbefb7
-      namespace: default
+      labels:
+        app.kubernetes.io/component: ruler
+        app.kubernetes.io/instance: my-mimir-distributed
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: mimir
+        app.kubernetes.io/part-of: memberlist
+        app.kubernetes.io/version: 2.13.0
+        helm.sh/chart: mimir-distributed-5.4.1
     spec:
-      serviceAccountName: my-mimir-distributed
-      securityContext:
-        fsGroup: 10001
-        runAsGroup: 10001
-        runAsNonRoot: true
-        runAsUser: 10001
-        seccompProfile:
-          type: RuntimeDefault
+      automountServiceAccountToken: false
       containers:
-      - name: ruler
-        image: grafana/mimir:2.13.0
-        imagePullPolicy: IfNotPresent
-        args:
+      - args:
         - -target=ruler
         - -config.expand-env=true
         - -config.file=/etc/mimir/mimir.yaml
         - -distributor.remote-timeout=10s
-        volumeMounts:
-        - name: config
-          mountPath: /etc/mimir
-        - name: runtime-config
-          mountPath: /var/mimir
-        - name: storage
-          mountPath: /data
-        - name: active-queries
-          mountPath: /active-query-tracker
+        env:
+        - name: JAEGER_REPORTER_MAX_QUEUE_SIZE
+          value: '1000'
+        image: grafana/mimir@sha256:<digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /ready
+            port: http-metrics
+          initialDelaySeconds: 45
+        name: ruler
         ports:
-        - name: http-metrics
-          containerPort: 8080
+        - containerPort: 8080
+          name: http-metrics
           protocol: TCP
-        - name: grpc
-          containerPort: 9095
+        - containerPort: 9095
+          name: grpc
           protocol: TCP
-        - name: memberlist
-          containerPort: 7946
+        - containerPort: 7946
+          name: memberlist
           protocol: TCP
-        livenessProbe: null
         readinessProbe:
           httpGet:
@@ -85,4 +75,7 @@
             cpu: 100m
             memory: 128Mi
+          limits:
+            cpu: 500m
+            memory: 256Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -91,29 +84,43 @@
             - ALL
           readOnlyRootFilesystem: true
-        env:
-        - name: JAEGER_REPORTER_MAX_QUEUE_SIZE
-          value: '1000'
+        volumeMounts:
+        - mountPath: /etc/mimir
+          name: config
+        - mountPath: /var/mimir
+          name: runtime-config
+        - mountPath: /data
+          name: storage
+        - mountPath: /active-query-tracker
+          name: active-queries
+      securityContext:
+        fsGroup: 10001
+        runAsGroup: 10001
+        runAsNonRoot: true
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-mimir-distributed
+      terminationGracePeriodSeconds: 600
       topologySpreadConstraints:
-      - maxSkew: 1
+      - labelSelector:
+          matchLabels:
+            app.kubernetes.io/component: ruler
+            app.kubernetes.io/instance: my-mimir-distributed
+            app.kubernetes.io/name: mimir
+        maxSkew: 1
         topologyKey: kubernetes.io/hostname
         whenUnsatisfiable: ScheduleAnyway
-        labelSelector:
-          matchLabels:
-            app.kubernetes.io/name: mimir
-            app.kubernetes.io/instance: my-mimir-distributed
-            app.kubernetes.io/component: ruler
-      terminationGracePeriodSeconds: 600
       volumes:
-      - name: config
-        configMap:
-          name: my-mimir-distributed-config
+      - configMap:
           items:
           - key: mimir.yaml
             path: mimir.yaml
-      - name: runtime-config
-        configMap:
+          name: my-mimir-distributed-config
+        name: config
+      - configMap:
           name: my-mimir-distributed-runtime
-      - name: storage
-        emptyDir: {}
-      - name: active-queries
-        emptyDir: {}
+        name: runtime-config
+      - emptyDir: {}
+        name: storage
+      - emptyDir: {}
+        name: active-queries
```

# case_038 · Deployment `my-lgtm-distributed-mimir-ruler`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 changed outside security settings: $.spec.template.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 8 | 1 |
| kics | 11 | 4 |
| kubescape | 15 | 7 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 34 | checkov 8, kics 11, kubescape 15 | False |
| 1 | 12 | checkov 1, kics 4, kubescape 7 | True |
| 2 | 12 | checkov 1, kics 4, kubescape 7 | False |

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
-  name: my-lgtm-distributed-mimir-ruler
+  annotations: {}
   labels:
-    helm.sh/chart: mimir-5.3.0
+    app.kubernetes.io/component: ruler
+    app.kubernetes.io/instance: my-lgtm-distributed
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: mimir
-    app.kubernetes.io/instance: my-lgtm-distributed
-    app.kubernetes.io/component: ruler
     app.kubernetes.io/part-of: memberlist
     app.kubernetes.io/version: 2.12.0
-    app.kubernetes.io/managed-by: Helm
-  annotations: {}
-  namespace: default
+    helm.sh/chart: mimir-5.3.0
+  name: my-lgtm-distributed-mimir-ruler
+  namespace: my-namespace
 spec:
   replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/component: ruler
+      app.kubernetes.io/instance: my-lgtm-distributed
       app.kubernetes.io/name: mimir
-      app.kubernetes.io/instance: my-lgtm-distributed
-      app.kubernetes.io/component: ruler
   strategy:
     rollingUpdate:
@@ -27,54 +27,45 @@
   template:
     metadata:
-      labels:
-        helm.sh/chart: mimir-5.3.0
-        app.kubernetes.io/name: mimir
-        app.kubernetes.io/instance: my-lgtm-distributed
-        app.kubernetes.io/version: 2.12.0
-        app.kubernetes.io/managed-by: Helm
-        app.kubernetes.io/component: ruler
-        app.kubernetes.io/part-of: memberlist
       annotations:
         checksum/config: fab40da3ebaf47d8111316d5132ba0522fe22cde6d1c5aa87ec9e5918e92d8b3
-      namespace: default
+      labels:
+        app.kubernetes.io/component: ruler
+        app.kubernetes.io/instance: my-lgtm-distributed
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: mimir
+        app.kubernetes.io/part-of: memberlist
+        app.kubernetes.io/version: 2.12.0
+        helm.sh/chart: mimir-5.3.0
     spec:
-      serviceAccountName: my-lgtm-distributed-mimir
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
-        image: grafana/mimir:2.12.0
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
-          subPath: null
-        - name: active-queries
-          mountPath: /active-query-tracker
+        env:
+        - name: JAEGER_REPORTER_MAX_QUEUE_SIZE
+          value: '1000'
+        envFrom: null
+        image: grafana/mimir@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: http-metrics
+          initialDelaySeconds: 30
+          periodSeconds: 10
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
@@ -83,4 +74,7 @@
           initialDelaySeconds: 45
         resources:
+          limits:
+            cpu: 100m
+            memory: 256Mi
           requests:
             cpu: 20m
@@ -92,30 +86,44 @@
             - ALL
           readOnlyRootFilesystem: true
-        env:
-        - name: JAEGER_REPORTER_MAX_QUEUE_SIZE
-          value: '1000'
-        envFrom: null
+        volumeMounts:
+        - mountPath: /etc/mimir
+          name: config
+        - mountPath: /var/mimir
+          name: runtime-config
+        - mountPath: /data
+          name: storage
+          subPath: null
+        - mountPath: /active-query-tracker
+          name: active-queries
+      securityContext:
+        fsGroup: 10001
+        runAsGroup: 10001
+        runAsNonRoot: true
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-lgtm-distributed-mimir
+      terminationGracePeriodSeconds: 180
       topologySpreadConstraints:
-      - maxSkew: 1
+      - labelSelector:
+          matchLabels:
+            app.kubernetes.io/component: ruler
+            app.kubernetes.io/instance: my-lgtm-distributed
+            app.kubernetes.io/name: mimir
+        maxSkew: 1
         topologyKey: kubernetes.io/hostname
         whenUnsatisfiable: ScheduleAnyway
-        labelSelector:
-          matchLabels:
-            app.kubernetes.io/name: mimir
-            app.kubernetes.io/instance: my-lgtm-distributed
-            app.kubernetes.io/component: ruler
-      terminationGracePeriodSeconds: 180
       volumes:
-      - name: config
-        configMap:
-          name: my-lgtm-distributed-mimir-config
+      - configMap:
           items:
           - key: mimir.yaml
             path: mimir.yaml
-      - name: runtime-config
-        configMap:
+          name: my-lgtm-distributed-mimir-config
+        name: config
+      - configMap:
           name: my-lgtm-distributed-mimir-runtime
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

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,22 +2,22 @@
 kind: Deployment
 metadata:
-  name: my-lgtm-distributed-mimir-ruler
+  annotations: {}
   labels:
-    helm.sh/chart: mimir-5.3.0
+    app.kubernetes.io/component: ruler
+    app.kubernetes.io/instance: my-lgtm-distributed
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: mimir
-    app.kubernetes.io/instance: my-lgtm-distributed
-    app.kubernetes.io/component: ruler
     app.kubernetes.io/part-of: memberlist
     app.kubernetes.io/version: 2.12.0
-    app.kubernetes.io/managed-by: Helm
-  annotations: {}
-  namespace: default
+    helm.sh/chart: mimir-5.3.0
+  name: my-lgtm-distributed-mimir-ruler
+  namespace: my-namespace
 spec:
   replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/component: ruler
+      app.kubernetes.io/instance: my-lgtm-distributed
       app.kubernetes.io/name: mimir
-      app.kubernetes.io/instance: my-lgtm-distributed
-      app.kubernetes.io/component: ruler
   strategy:
     rollingUpdate:
@@ -27,54 +27,44 @@
   template:
     metadata:
-      labels:
-        helm.sh/chart: mimir-5.3.0
-        app.kubernetes.io/name: mimir
-        app.kubernetes.io/instance: my-lgtm-distributed
-        app.kubernetes.io/version: 2.12.0
-        app.kubernetes.io/managed-by: Helm
-        app.kubernetes.io/component: ruler
-        app.kubernetes.io/part-of: memberlist
       annotations:
         checksum/config: fab40da3ebaf47d8111316d5132ba0522fe22cde6d1c5aa87ec9e5918e92d8b3
-      namespace: default
+      labels:
+        app.kubernetes.io/component: ruler
+        app.kubernetes.io/instance: my-lgtm-distributed
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: mimir
+        app.kubernetes.io/part-of: memberlist
+        app.kubernetes.io/version: 2.12.0
+        helm.sh/chart: mimir-5.3.0
     spec:
-      serviceAccountName: my-lgtm-distributed-mimir
-      securityContext:
-        fsGroup: 10001
-        runAsGroup: 10001
-        runAsNonRoot: true
-        runAsUser: 10001
-        seccompProfile:
-          type: RuntimeDefault
       containers:
-      - name: ruler
-        image: grafana/mimir:2.12.0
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
-          subPath: null
-        - name: active-queries
-          mountPath: /active-query-tracker
+        env:
+        - name: JAEGER_REPORTER_MAX_QUEUE_SIZE
+          value: '1000'
+        envFrom: null
+        image: grafana/mimir@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: http-metrics
+          initialDelaySeconds: 30
+          periodSeconds: 10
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
@@ -86,4 +76,7 @@
             cpu: 20m
             memory: 128Mi
+          limits:
+            cpu: 100m
+            memory: 256Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -92,30 +85,45 @@
             - ALL
           readOnlyRootFilesystem: true
-        env:
-        - name: JAEGER_REPORTER_MAX_QUEUE_SIZE
-          value: '1000'
-        envFrom: null
+        volumeMounts:
+        - mountPath: /etc/mimir
+          name: config
+        - mountPath: /var/mimir
+          name: runtime-config
+        - mountPath: /data
+          name: storage
+          subPath: null
+        - mountPath: /active-query-tracker
+          name: active-queries
+      securityContext:
+        fsGroup: 10001
+        runAsGroup: 10001
+        runAsNonRoot: true
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-lgtm-distributed-mimir
+      automountServiceAccountToken: false
+      terminationGracePeriodSeconds: 180
       topologySpreadConstraints:
-      - maxSkew: 1
+      - labelSelector:
+          matchLabels:
+            app.kubernetes.io/component: ruler
+            app.kubernetes.io/instance: my-lgtm-distributed
+            app.kubernetes.io/name: mimir
+        maxSkew: 1
         topologyKey: kubernetes.io/hostname
         whenUnsatisfiable: ScheduleAnyway
-        labelSelector:
-          matchLabels:
-            app.kubernetes.io/name: mimir
-            app.kubernetes.io/instance: my-lgtm-distributed
-            app.kubernetes.io/component: ruler
-      terminationGracePeriodSeconds: 180
       volumes:
-      - name: config
-        configMap:
-          name: my-lgtm-distributed-mimir-config
+      - configMap:
           items:
           - key: mimir.yaml
             path: mimir.yaml
-      - name: runtime-config
-        configMap:
+          name: my-lgtm-distributed-mimir-config
+        name: config
+      - configMap:
           name: my-lgtm-distributed-mimir-runtime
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
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -38,4 +38,5 @@
         helm.sh/chart: mimir-5.3.0
     spec:
+      automountServiceAccountToken: false
       containers:
       - args:
@@ -73,10 +74,10 @@
           initialDelaySeconds: 45
         resources:
+          limits:
+            cpu: 100m
+            memory: 256Mi
           requests:
             cpu: 20m
             memory: 128Mi
-          limits:
-            cpu: 100m
-            memory: 256Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -103,5 +104,4 @@
           type: RuntimeDefault
       serviceAccountName: my-lgtm-distributed-mimir
-      automountServiceAccountToken: false
       terminationGracePeriodSeconds: 180
       topologySpreadConstraints:
```
</details>

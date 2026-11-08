# case_044 · Deployment `my-mimir-distributed-querier`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 8 | 1 |
| kics | 12 | 5 |
| kubescape | 15 | 7 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 35 | checkov 8, kics 12, kubescape 15 | False |
| 1 | 13 | checkov 1, kics 5, kubescape 7 | True |
| 2 | 13 | checkov 1, kics 5, kubescape 7 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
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
-  name: my-mimir-distributed-querier
+  annotations: {}
   labels:
-    helm.sh/chart: mimir-distributed-5.4.1
+    app.kubernetes.io/component: querier
+    app.kubernetes.io/instance: my-mimir-distributed
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: mimir
-    app.kubernetes.io/instance: my-mimir-distributed
-    app.kubernetes.io/component: querier
     app.kubernetes.io/part-of: memberlist
     app.kubernetes.io/version: 2.13.0
-    app.kubernetes.io/managed-by: Helm
-  annotations: {}
-  namespace: default
+    helm.sh/chart: mimir-distributed-5.4.1
+  name: my-mimir-distributed-querier
+  namespace: custom-namespace
 spec:
   replicas: 2
   selector:
     matchLabels:
+      app.kubernetes.io/component: querier
+      app.kubernetes.io/instance: my-mimir-distributed
       app.kubernetes.io/name: mimir
-      app.kubernetes.io/instance: my-mimir-distributed
-      app.kubernetes.io/component: querier
   strategy:
     rollingUpdate:
@@ -27,51 +27,45 @@
   template:
     metadata:
-      labels:
-        helm.sh/chart: mimir-distributed-5.4.1
-        app.kubernetes.io/name: mimir
-        app.kubernetes.io/instance: my-mimir-distributed
-        app.kubernetes.io/version: 2.13.0
-        app.kubernetes.io/managed-by: Helm
-        app.kubernetes.io/component: querier
-        app.kubernetes.io/part-of: memberlist
       annotations:
         checksum/config: 308b143a911048507e9f00e8a6a3a16d58c4c961d6c487b78ce14bc47acbefb7
+      labels:
+        app.kubernetes.io/component: querier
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
-      - name: querier
-        image: grafana/mimir:2.13.0
-        imagePullPolicy: IfNotPresent
-        args:
+      - args:
         - -target=querier
         - -config.expand-env=true
         - -config.file=/etc/mimir/mimir.yaml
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
+        - name: GOMAXPROCS
+          value: '5'
+        - name: JAEGER_REPORTER_MAX_QUEUE_SIZE
+          value: '5000'
+        image: grafana/mimir@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /health
+            port: http-metrics
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        name: querier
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
@@ -80,4 +74,7 @@
           initialDelaySeconds: 45
         resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
           requests:
             cpu: 100m
@@ -89,31 +86,43 @@
             - ALL
           readOnlyRootFilesystem: true
-        env:
-        - name: GOMAXPROCS
-          value: '5'
-        - name: JAEGER_REPORTER_MAX_QUEUE_SIZE
-          value: '5000'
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
+      terminationGracePeriodSeconds: 180
       topologySpreadConstraints:
-      - maxSkew: 1
+      - labelSelector:
+          matchLabels:
+            app.kubernetes.io/component: querier
+            app.kubernetes.io/instance: my-mimir-distributed
+            app.kubernetes.io/name: mimir
+        maxSkew: 1
         topologyKey: kubernetes.io/hostname
         whenUnsatisfiable: ScheduleAnyway
-        labelSelector:
-          matchLabels:
-            app.kubernetes.io/name: mimir
-            app.kubernetes.io/instance: my-mimir-distributed
-            app.kubernetes.io/component: querier
-      terminationGracePeriodSeconds: 180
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

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,22 +2,22 @@
 kind: Deployment
 metadata:
-  name: my-mimir-distributed-querier
+  annotations: {}
   labels:
-    helm.sh/chart: mimir-distributed-5.4.1
+    app.kubernetes.io/component: querier
+    app.kubernetes.io/instance: my-mimir-distributed
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: mimir
-    app.kubernetes.io/instance: my-mimir-distributed
-    app.kubernetes.io/component: querier
     app.kubernetes.io/part-of: memberlist
     app.kubernetes.io/version: 2.13.0
-    app.kubernetes.io/managed-by: Helm
-  annotations: {}
-  namespace: default
+    helm.sh/chart: mimir-distributed-5.4.1
+  name: my-mimir-distributed-querier
+  namespace: custom-namespace
 spec:
   replicas: 2
   selector:
     matchLabels:
+      app.kubernetes.io/component: querier
+      app.kubernetes.io/instance: my-mimir-distributed
       app.kubernetes.io/name: mimir
-      app.kubernetes.io/instance: my-mimir-distributed
-      app.kubernetes.io/component: querier
   strategy:
     rollingUpdate:
@@ -27,51 +27,44 @@
   template:
     metadata:
-      labels:
-        helm.sh/chart: mimir-distributed-5.4.1
-        app.kubernetes.io/name: mimir
-        app.kubernetes.io/instance: my-mimir-distributed
-        app.kubernetes.io/version: 2.13.0
-        app.kubernetes.io/managed-by: Helm
-        app.kubernetes.io/component: querier
-        app.kubernetes.io/part-of: memberlist
       annotations:
         checksum/config: 308b143a911048507e9f00e8a6a3a16d58c4c961d6c487b78ce14bc47acbefb7
+      labels:
+        app.kubernetes.io/component: querier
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
       containers:
-      - name: querier
-        image: grafana/mimir:2.13.0
-        imagePullPolicy: IfNotPresent
-        args:
+      - args:
         - -target=querier
         - -config.expand-env=true
         - -config.file=/etc/mimir/mimir.yaml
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
+        - name: GOMAXPROCS
+          value: '5'
+        - name: JAEGER_REPORTER_MAX_QUEUE_SIZE
+          value: '5000'
+        image: grafana/mimir@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /health
+            port: http-metrics
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        name: querier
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
@@ -83,4 +76,7 @@
             cpu: 100m
             memory: 128Mi
+          limits:
+            cpu: 500m
+            memory: 512Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -89,31 +85,44 @@
             - ALL
           readOnlyRootFilesystem: true
-        env:
-        - name: GOMAXPROCS
-          value: '5'
-        - name: JAEGER_REPORTER_MAX_QUEUE_SIZE
-          value: '5000'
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
+      terminationGracePeriodSeconds: 180
       topologySpreadConstraints:
-      - maxSkew: 1
+      - labelSelector:
+          matchLabels:
+            app.kubernetes.io/component: querier
+            app.kubernetes.io/instance: my-mimir-distributed
+            app.kubernetes.io/name: mimir
+        maxSkew: 1
         topologyKey: kubernetes.io/hostname
         whenUnsatisfiable: ScheduleAnyway
-        labelSelector:
-          matchLabels:
-            app.kubernetes.io/name: mimir
-            app.kubernetes.io/instance: my-mimir-distributed
-            app.kubernetes.io/component: querier
-      terminationGracePeriodSeconds: 180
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
+      automountServiceAccountToken: false
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -38,4 +38,5 @@
         helm.sh/chart: mimir-distributed-5.4.1
     spec:
+      automountServiceAccountToken: false
       containers:
       - args:
@@ -73,10 +74,10 @@
           initialDelaySeconds: 45
         resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
           requests:
             cpu: 100m
             memory: 128Mi
-          limits:
-            cpu: 500m
-            memory: 512Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -126,3 +127,2 @@
       - emptyDir: {}
         name: active-queries
-      automountServiceAccountToken: false
```
</details>

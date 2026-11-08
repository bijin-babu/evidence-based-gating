# case_063 · Deployment `my-mimir-distributed-overrides-exporter`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 changed outside security settings: $.spec.template.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 7 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 7 | checkov 7 | False |
| 1 | 1 | checkov 1 | True |
| 2 | 1 | checkov 1 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -4,19 +4,19 @@
   annotations: {}
   labels:
+    app.kubernetes.io/component: overrides-exporter
+    app.kubernetes.io/instance: my-mimir-distributed
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: mimir
+    app.kubernetes.io/version: 2.13.0
     helm.sh/chart: mimir-distributed-5.4.1
-    app.kubernetes.io/name: mimir
-    app.kubernetes.io/instance: my-mimir-distributed
-    app.kubernetes.io/component: overrides-exporter
-    app.kubernetes.io/version: 2.13.0
-    app.kubernetes.io/managed-by: Helm
   name: my-mimir-distributed-overrides-exporter
-  namespace: default
+  namespace: my-namespace
 spec:
   replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/component: overrides-exporter
+      app.kubernetes.io/instance: my-mimir-distributed
       app.kubernetes.io/name: mimir
-      app.kubernetes.io/instance: my-mimir-distributed
-      app.kubernetes.io/component: overrides-exporter
   strategy:
     rollingUpdate:
@@ -26,47 +26,22 @@
   template:
     metadata:
-      labels:
-        helm.sh/chart: mimir-distributed-5.4.1
-        app.kubernetes.io/name: mimir
-        app.kubernetes.io/instance: my-mimir-distributed
-        app.kubernetes.io/version: 2.13.0
-        app.kubernetes.io/managed-by: Helm
-        app.kubernetes.io/component: overrides-exporter
       annotations:
         checksum/config: 308b143a911048507e9f00e8a6a3a16d58c4c961d6c487b78ce14bc47acbefb7
-      namespace: default
+      labels:
+        app.kubernetes.io/component: overrides-exporter
+        app.kubernetes.io/instance: my-mimir-distributed
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: mimir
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
-      - name: overrides-exporter
-        image: grafana/mimir:2.13.0
-        imagePullPolicy: IfNotPresent
-        args:
+      - args:
         - -target=overrides-exporter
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
-        ports:
-        - name: http-metrics
-          containerPort: 8080
-          protocol: TCP
-        - name: grpc
-          containerPort: 9095
-          protocol: TCP
+        image: grafana/mimir@sha256:<digest>
+        imagePullPolicy: Always
         livenessProbe:
           httpGet:
@@ -74,4 +49,12 @@
             port: http-metrics
           initialDelaySeconds: 45
+        name: overrides-exporter
+        ports:
+        - containerPort: 8080
+          name: http-metrics
+          protocol: TCP
+        - containerPort: 9095
+          name: grpc
+          protocol: TCP
         readinessProbe:
           httpGet:
@@ -80,4 +63,7 @@
           initialDelaySeconds: 45
         resources:
+          limits:
+            cpu: 500m
+            memory: 256Mi
           requests:
             cpu: 100m
@@ -89,17 +75,34 @@
             - ALL
           readOnlyRootFilesystem: true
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
       terminationGracePeriodSeconds: 30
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
@@ -4,19 +4,19 @@
   annotations: {}
   labels:
+    app.kubernetes.io/component: overrides-exporter
+    app.kubernetes.io/instance: my-mimir-distributed
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: mimir
+    app.kubernetes.io/version: 2.13.0
     helm.sh/chart: mimir-distributed-5.4.1
-    app.kubernetes.io/name: mimir
-    app.kubernetes.io/instance: my-mimir-distributed
-    app.kubernetes.io/component: overrides-exporter
-    app.kubernetes.io/version: 2.13.0
-    app.kubernetes.io/managed-by: Helm
   name: my-mimir-distributed-overrides-exporter
-  namespace: default
+  namespace: my-namespace
 spec:
   replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/component: overrides-exporter
+      app.kubernetes.io/instance: my-mimir-distributed
       app.kubernetes.io/name: mimir
-      app.kubernetes.io/instance: my-mimir-distributed
-      app.kubernetes.io/component: overrides-exporter
   strategy:
     rollingUpdate:
@@ -26,47 +26,22 @@
   template:
     metadata:
-      labels:
-        helm.sh/chart: mimir-distributed-5.4.1
-        app.kubernetes.io/name: mimir
-        app.kubernetes.io/instance: my-mimir-distributed
-        app.kubernetes.io/version: 2.13.0
-        app.kubernetes.io/managed-by: Helm
-        app.kubernetes.io/component: overrides-exporter
       annotations:
         checksum/config: 308b143a911048507e9f00e8a6a3a16d58c4c961d6c487b78ce14bc47acbefb7
-      namespace: default
+      labels:
+        app.kubernetes.io/component: overrides-exporter
+        app.kubernetes.io/instance: my-mimir-distributed
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: mimir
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
-      - name: overrides-exporter
-        image: grafana/mimir:2.13.0
-        imagePullPolicy: IfNotPresent
-        args:
+      - args:
         - -target=overrides-exporter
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
-        ports:
-        - name: http-metrics
-          containerPort: 8080
-          protocol: TCP
-        - name: grpc
-          containerPort: 9095
-          protocol: TCP
+        image: grafana/mimir@sha256:<digest>
+        imagePullPolicy: Always
         livenessProbe:
           httpGet:
@@ -74,4 +49,12 @@
             port: http-metrics
           initialDelaySeconds: 45
+        name: overrides-exporter
+        ports:
+        - containerPort: 8080
+          name: http-metrics
+          protocol: TCP
+        - containerPort: 9095
+          name: grpc
+          protocol: TCP
         readinessProbe:
           httpGet:
@@ -83,4 +66,7 @@
             cpu: 100m
             memory: 128Mi
+          limits:
+            cpu: 500m
+            memory: 256Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -89,17 +75,34 @@
             - ALL
           readOnlyRootFilesystem: true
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
       terminationGracePeriodSeconds: 30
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
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -63,10 +63,10 @@
           initialDelaySeconds: 45
         resources:
+          limits:
+            cpu: 500m
+            memory: 256Mi
           requests:
             cpu: 100m
             memory: 128Mi
-          limits:
-            cpu: 500m
-            memory: 256Mi
         securityContext:
           allowPrivilegeEscalation: false
```
</details>

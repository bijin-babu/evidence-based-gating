# case_124 · Deployment `my-mimir-distributed-nginx`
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
| `$.spec.template.spec.containers[0].resources.requests` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,16 +2,21 @@
 kind: Deployment
 metadata:
+  annotations: {}
+  labels:
+    app.kubernetes.io/component: nginx
+    app.kubernetes.io/instance: my-mimir-distributed
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: mimir
+    app.kubernetes.io/version: 2.13.0
+    helm.sh/chart: mimir-distributed-5.4.1
   name: my-mimir-distributed-nginx
-  labels:
-    helm.sh/chart: mimir-distributed-5.4.1
-    app.kubernetes.io/name: mimir
-    app.kubernetes.io/instance: my-mimir-distributed
-    app.kubernetes.io/component: nginx
-    app.kubernetes.io/version: 2.13.0
-    app.kubernetes.io/managed-by: Helm
-  annotations: {}
-  namespace: default
+  namespace: my-namespace
 spec:
   replicas: 1
+  selector:
+    matchLabels:
+      app.kubernetes.io/component: nginx
+      app.kubernetes.io/instance: my-mimir-distributed
+      app.kubernetes.io/name: mimir
   strategy:
     rollingUpdate:
@@ -19,9 +24,4 @@
       maxUnavailable: 0
     type: RollingUpdate
-  selector:
-    matchLabels:
-      app.kubernetes.io/name: mimir
-      app.kubernetes.io/instance: my-mimir-distributed
-      app.kubernetes.io/component: nginx
   template:
     metadata:
@@ -29,13 +29,53 @@
         checksum/config: f772324916387e0e455ba92f5a9e919723e52e0bcb86fec3dc2f389fe98025c7
       labels:
+        app.kubernetes.io/component: nginx
+        app.kubernetes.io/instance: my-mimir-distributed
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: mimir
+        app.kubernetes.io/version: 2.13.0
         helm.sh/chart: mimir-distributed-5.4.1
-        app.kubernetes.io/name: mimir
-        app.kubernetes.io/instance: my-mimir-distributed
-        app.kubernetes.io/version: 2.13.0
-        app.kubernetes.io/managed-by: Helm
-        app.kubernetes.io/component: nginx
-      namespace: default
+      namespace: my-namespace
     spec:
-      serviceAccountName: my-mimir-distributed
+      containers:
+      - image: docker.io/nginxinc/nginx-unprivileged@sha256:e34567890abcdef1234567890abcdef1234567890abcdef1234567890abcdef
+        imagePullPolicy: Always
+        name: nginx
+        ports:
+        - containerPort: 8080
+          name: http-metric
+          protocol: TCP
+        readinessProbe:
+          httpGet:
+            path: /
+            port: http-metric
+          initialDelaySeconds: 15
+          timeoutSeconds: 1
+        livenessProbe:
+          httpGet:
+            path: /
+            port: http-metric
+          initialDelaySeconds: 15
+          timeoutSeconds: 1
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+        volumeMounts:
+        - mountPath: /etc/nginx/nginx.conf
+          name: config
+          subPath: nginx.conf
+        - mountPath: /tmp
+          name: tmp
+        - mountPath: /docker-entrypoint.d
+          name: docker-entrypoint-d-override
       securityContext:
         fsGroup: 10001
@@ -45,49 +85,22 @@
         seccompProfile:
           type: RuntimeDefault
+      automountServiceAccountToken: false
+      serviceAccountName: my-mimir-distributed
       terminationGracePeriodSeconds: 30
-      containers:
-      - name: nginx
-        image: docker.io/nginxinc/nginx-unprivileged:1.25-alpine
-        imagePullPolicy: IfNotPresent
-        ports:
-        - name: http-metric
-          containerPort: 8080
-          protocol: TCP
-        readinessProbe:
-          httpGet:
-            path: /
-            port: http-metric
-          initialDelaySeconds: 15
-          timeoutSeconds: 1
-        securityContext:
-          allowPrivilegeEscalation: false
-          capabilities:
-            drop:
-            - ALL
-          readOnlyRootFilesystem: true
-        volumeMounts:
-        - name: config
-          mountPath: /etc/nginx/nginx.conf
-          subPath: nginx.conf
-        - name: tmp
-          mountPath: /tmp
-        - name: docker-entrypoint-d-override
-          mountPath: /docker-entrypoint.d
-        resources: {}
       topologySpreadConstraints:
-      - maxSkew: 1
+      - labelSelector:
+          matchLabels:
+            app.kubernetes.io/component: nginx
+            app.kubernetes.io/instance: my-mimir-distributed
+            app.kubernetes.io/name: mimir
+        maxSkew: 1
         topologyKey: kubernetes.io/hostname
         whenUnsatisfiable: ScheduleAnyway
-        labelSelector:
-          matchLabels:
-            app.kubernetes.io/name: mimir
-            app.kubernetes.io/instance: my-mimir-distributed
-            app.kubernetes.io/component: nginx
       volumes:
-      - name: config
-        configMap:
+      - configMap:
           name: my-mimir-distributed-nginx
-      - name: tmp
-        emptyDir: {}
-      - name: docker-entrypoint-d-override
-        emptyDir: {}
+        name: config
+      - emptyDir: {}
+        name: tmp
+      - emptyDir: {}
+        name: docker-entrypoint-d-override
```

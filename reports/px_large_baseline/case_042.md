# case_042 · Deployment `my-harbor-jobservice`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,41 +2,30 @@
 kind: Deployment
 metadata:
-  name: my-harbor-jobservice
   labels:
+    app: harbor
+    app.kubernetes.io/component: jobservice
+    app.kubernetes.io/instance: my-harbor
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: harbor
+    app.kubernetes.io/part-of: harbor
+    app.kubernetes.io/version: 2.11.1
+    chart: harbor
+    component: jobservice
     heritage: Helm
     release: my-harbor
-    chart: harbor
-    app: harbor
-    app.kubernetes.io/instance: my-harbor
-    app.kubernetes.io/name: harbor
-    app.kubernetes.io/managed-by: Helm
-    app.kubernetes.io/part-of: harbor
-    app.kubernetes.io/version: 2.11.1
-    component: jobservice
-    app.kubernetes.io/component: jobservice
+  name: my-harbor-jobservice
+  namespace: my-namespace
 spec:
   replicas: 1
   revisionHistoryLimit: 10
+  selector:
+    matchLabels:
+      app: harbor
+      component: jobservice
+      release: my-harbor
   strategy:
     type: RollingUpdate
-  selector:
-    matchLabels:
-      release: my-harbor
-      app: harbor
-      component: jobservice
   template:
     metadata:
-      labels:
-        heritage: Helm
-        release: my-harbor
-        chart: harbor
-        app: harbor
-        app.kubernetes.io/instance: my-harbor
-        app.kubernetes.io/name: harbor
-        app.kubernetes.io/managed-by: Helm
-        app.kubernetes.io/part-of: harbor
-        app.kubernetes.io/version: 2.11.1
-        component: jobservice
-        app.kubernetes.io/component: jobservice
       annotations:
         checksum/configmap: 84b8b844eb6f0f80d173b435b1709af6c1ae7847f040a6adf6543405e0de3e95
@@ -44,34 +33,49 @@
         checksum/secret: 39ef1613a1903a11876cd796d354a319009083d15ec4f05336896b4457a27c05
         checksum/secret-core: 523209454f05bcffa6fa9b3f7e86d773aeb80b9d643f05d22aea7ac1a1299b59
+      labels:
+        app: harbor
+        app.kubernetes.io/component: jobservice
+        app.kubernetes.io/instance: my-harbor
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: harbor
+        app.kubernetes.io/part-of: harbor
+        app.kubernetes.io/version: 2.11.1
+        chart: harbor
+        component: jobservice
+        heritage: Helm
+        release: my-harbor
     spec:
-      securityContext:
-        runAsUser: 10000
-        fsGroup: 10000
       automountServiceAccountToken: false
-      terminationGracePeriodSeconds: 120
       containers:
-      - name: jobservice
-        image: goharbor/harbor-jobservice:v2.11.1
-        imagePullPolicy: IfNotPresent
+      - env:
+        - name: CORE_SECRET
+          valueFrom:
+            secretKeyRef:
+              key: secret
+              name: my-harbor-core
+        envFrom:
+        - configMapRef:
+            name: my-harbor-jobservice-env
+        - secretRef:
+            name: my-harbor-jobservice
+        image: goharbor/harbor-jobservice@sha256:<digest>
+        imagePullPolicy: Always
         livenessProbe:
           httpGet:
             path: /api/v1/stats
+            port: 8080
             scheme: HTTP
-            port: 8080
           initialDelaySeconds: 300
           periodSeconds: 10
+        name: jobservice
+        ports:
+        - containerPort: 8080
         readinessProbe:
           httpGet:
             path: /api/v1/stats
+            port: 8080
             scheme: HTTP
-            port: 8080
           initialDelaySeconds: 20
           periodSeconds: 10
-        env:
-        - name: CORE_SECRET
-          valueFrom:
-            secretKeyRef:
-              name: my-harbor-core
-              key: secret
         securityContext:
           allowPrivilegeEscalation: false
@@ -83,22 +87,27 @@
           seccompProfile:
             type: RuntimeDefault
-        envFrom:
-        - configMapRef:
-            name: my-harbor-jobservice-env
-        - secretRef:
-            name: my-harbor-jobservice
-        ports:
-        - containerPort: 8080
+          readOnlyRootFilesystem: true
         volumeMounts:
-        - name: jobservice-config
-          mountPath: /etc/jobservice/config.yml
+        - mountPath: /etc/jobservice/config.yml
+          name: jobservice-config
           subPath: config.yml
-        - name: job-logs
-          mountPath: /var/log/jobs
+        - mountPath: /var/log/jobs
+          name: job-logs
           subPath: null
+        resources:
+          requests:
+            memory: 256Mi
+            cpu: 100m
+          limits:
+            memory: 512Mi
+            cpu: 500m
+      securityContext:
+        fsGroup: 10000
+        runAsUser: 10000
+      terminationGracePeriodSeconds: 120
       volumes:
-      - name: jobservice-config
-        configMap:
+      - configMap:
           name: my-harbor-jobservice
+        name: jobservice-config
       - name: job-logs
         persistentVolumeClaim:
```

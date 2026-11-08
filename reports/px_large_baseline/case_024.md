# case_024 · Deployment `my-lgtm-distributed-loki-gateway`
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
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,45 +2,63 @@
 kind: Deployment
 metadata:
+  labels:
+    app.kubernetes.io/component: gateway
+    app.kubernetes.io/instance: my-lgtm-distributed
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: loki
+    app.kubernetes.io/version: 2.9.6
+    helm.sh/chart: loki-0.79.0
   name: my-lgtm-distributed-loki-gateway
-  labels:
-    helm.sh/chart: loki-0.79.0
-    app.kubernetes.io/name: loki
-    app.kubernetes.io/instance: my-lgtm-distributed
-    app.kubernetes.io/version: 2.9.6
-    app.kubernetes.io/managed-by: Helm
-    app.kubernetes.io/component: gateway
+  namespace: my-namespace
 spec:
   replicas: 1
-  strategy:
-    type: RollingUpdate
   revisionHistoryLimit: 10
   selector:
     matchLabels:
+      app.kubernetes.io/component: gateway
+      app.kubernetes.io/instance: my-lgtm-distributed
       app.kubernetes.io/name: loki
-      app.kubernetes.io/instance: my-lgtm-distributed
-      app.kubernetes.io/component: gateway
+  strategy:
+    type: RollingUpdate
   template:
     metadata:
       annotations:
         checksum/config: cd33fed478cdf471bec3aa602a7975c44da43e5a8a319aa477ab9a30322d3c7e
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
+        app.kubernetes.io/component: gateway
+        app.kubernetes.io/instance: my-lgtm-distributed
         app.kubernetes.io/name: loki
-        app.kubernetes.io/instance: my-lgtm-distributed
-        app.kubernetes.io/component: gateway
     spec:
-      serviceAccountName: my-lgtm-distributed-loki
-      securityContext:
-        fsGroup: 101
-        runAsGroup: 101
-        runAsNonRoot: true
-        runAsUser: 101
-      terminationGracePeriodSeconds: 30
+      affinity:
+        podAntiAffinity:
+          preferredDuringSchedulingIgnoredDuringExecution:
+          - podAffinityTerm:
+              labelSelector:
+                matchLabels:
+                  app.kubernetes.io/component: gateway
+                  app.kubernetes.io/instance: my-lgtm-distributed
+                  app.kubernetes.io/name: loki
+              topologyKey: failure-domain.beta.kubernetes.io/zone
+            weight: 100
+          requiredDuringSchedulingIgnoredDuringExecution:
+          - labelSelector:
+              matchLabels:
+                app.kubernetes.io/component: gateway
+                app.kubernetes.io/instance: my-lgtm-distributed
+                app.kubernetes.io/name: loki
+            topologyKey: kubernetes.io/hostname
       containers:
-      - name: nginx
-        image: docker.io/nginxinc/nginx-unprivileged:1.20.2-alpine
-        imagePullPolicy: IfNotPresent
+      - image: docker.io/nginxinc/nginx-unprivileged@sha256:<image-digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /
+            port: http
+          initialDelaySeconds: 30
+        name: nginx
         ports:
-        - name: http
-          containerPort: 8080
+        - containerPort: 8080
+          name: http
           protocol: TCP
         readinessProbe:
@@ -50,9 +68,11 @@
           initialDelaySeconds: 15
           timeoutSeconds: 1
-        livenessProbe:
-          httpGet:
-            path: /
-            port: http
-          initialDelaySeconds: 30
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -61,36 +81,26 @@
             - ALL
           readOnlyRootFilesystem: true
+          runAsUser: 10001
         volumeMounts:
-        - name: config
-          mountPath: /etc/nginx
-        - name: tmp
-          mountPath: /tmp
-        - name: docker-entrypoint-d-override
-          mountPath: /docker-entrypoint.d
-        resources: {}
-      affinity:
-        podAntiAffinity:
-          requiredDuringSchedulingIgnoredDuringExecution:
-          - labelSelector:
-              matchLabels:
-                app.kubernetes.io/name: loki
-                app.kubernetes.io/instance: my-lgtm-distributed
-                app.kubernetes.io/component: gateway
-            topologyKey: kubernetes.io/hostname
-          preferredDuringSchedulingIgnoredDuringExecution:
-          - weight: 100
-            podAffinityTerm:
-              labelSelector:
-                matchLabels:
-                  app.kubernetes.io/name: loki
-                  app.kubernetes.io/instance: my-lgtm-distributed
-                  app.kubernetes.io/component: gateway
-              topologyKey: failure-domain.beta.kubernetes.io/zone
+        - mountPath: /etc/nginx
+          name: config
+        - mountPath: /tmp
+          name: tmp
+        - mountPath: /docker-entrypoint.d
+          name: docker-entrypoint-d-override
+      securityContext:
+        fsGroup: 101
+        runAsGroup: 101
+        runAsNonRoot: true
+        runAsUser: 10001
+      serviceAccountName: my-lgtm-distributed-loki
+      automountServiceAccountToken: false
+      terminationGracePeriodSeconds: 30
       volumes:
-      - name: config
-        configMap:
+      - configMap:
           name: my-lgtm-distributed-loki-gateway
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

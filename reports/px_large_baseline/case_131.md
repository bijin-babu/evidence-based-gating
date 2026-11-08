# case_131 · Deployment `my-kubernetes-dashboard-web`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -1,15 +1,16 @@
+apiVersion: apps/v1
 kind: Deployment
-apiVersion: apps/v1
 metadata:
+  annotations: null
   labels:
-    helm.sh/chart: kubernetes-dashboard-7.6.1
+    app.kubernetes.io/component: web
     app.kubernetes.io/instance: my-kubernetes-dashboard
     app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: kubernetes-dashboard-web
     app.kubernetes.io/part-of: kubernetes-dashboard
-    app.kubernetes.io/name: kubernetes-dashboard-web
     app.kubernetes.io/version: 1.4.0
-    app.kubernetes.io/component: web
-  annotations: null
+    helm.sh/chart: kubernetes-dashboard-7.6.1
   name: my-kubernetes-dashboard-web
+  namespace: my-namespace
 spec:
   replicas: 1
@@ -18,23 +19,21 @@
     matchLabels:
       app.kubernetes.io/instance: my-kubernetes-dashboard
+      app.kubernetes.io/name: kubernetes-dashboard-web
       app.kubernetes.io/part-of: kubernetes-dashboard
-      app.kubernetes.io/name: kubernetes-dashboard-web
   template:
     metadata:
+      annotations: null
       labels:
-        helm.sh/chart: kubernetes-dashboard-7.6.1
+        app.kubernetes.io/component: web
         app.kubernetes.io/instance: my-kubernetes-dashboard
         app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: kubernetes-dashboard-web
         app.kubernetes.io/part-of: kubernetes-dashboard
-        app.kubernetes.io/name: kubernetes-dashboard-web
         app.kubernetes.io/version: 1.4.0
-        app.kubernetes.io/component: web
-      annotations: null
+        helm.sh/chart: kubernetes-dashboard-7.6.1
     spec:
+      automountServiceAccountToken: false
       containers:
-      - name: kubernetes-dashboard-web
-        image: docker.io/kubernetesui/dashboard-web:1.4.0
-        imagePullPolicy: IfNotPresent
-        args:
+      - args:
         - --namespace=default
         - --settings-config-map-name=my-kubernetes-dashboard-web-settings
@@ -43,18 +42,25 @@
           valueFrom:
             resourceFieldRef:
+              divisor: 1m
               resource: limits.cpu
-              divisor: 1m
         - name: GOMEMLIMIT
           valueFrom:
             resourceFieldRef:
+              divisor: 1Mi
               resource: limits.memory
-              divisor: 1Mi
+        image: docker.io/kubernetesui/dashboard-web@sha256:abcdef1234567890
+        imagePullPolicy: Always
+        name: kubernetes-dashboard-web
         ports:
         - containerPort: 8000
           name: web
           protocol: TCP
-        volumeMounts:
-        - mountPath: /tmp
-          name: tmp-volume
+        resources:
+          limits:
+            cpu: 250m
+            memory: 400Mi
+          requests:
+            cpu: 100m
+            memory: 200Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -64,19 +70,27 @@
           readOnlyRootFilesystem: true
           runAsGroup: 2001
-          runAsUser: 1001
-        resources:
-          limits:
-            cpu: 250m
-            memory: 400Mi
-          requests:
-            cpu: 100m
-            memory: 200Mi
-      automountServiceAccountToken: true
+          runAsUser: 10001
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8000
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8000
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        volumeMounts:
+        - mountPath: /tmp
+          name: tmp-volume
       securityContext:
         runAsNonRoot: true
+        runAsUser: 10001
         seccompProfile:
           type: RuntimeDefault
+      serviceAccountName: my-kubernetes-dashboard-web
       volumes:
       - emptyDir: {}
         name: tmp-volume
-      serviceAccountName: my-kubernetes-dashboard-web
```

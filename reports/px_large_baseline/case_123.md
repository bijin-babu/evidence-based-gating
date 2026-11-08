# case_123 · Deployment `my-uptime-kuma`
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
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,17 +2,18 @@
 kind: Deployment
 metadata:
+  labels:
+    app.kubernetes.io/instance: my-uptime-kuma
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: uptime-kuma
+    app.kubernetes.io/version: 1.23.13
+    helm.sh/chart: uptime-kuma-2.19.4
   name: my-uptime-kuma
-  labels:
-    helm.sh/chart: uptime-kuma-2.19.4
-    app.kubernetes.io/name: uptime-kuma
-    app.kubernetes.io/instance: my-uptime-kuma
-    app.kubernetes.io/version: 1.23.13
-    app.kubernetes.io/managed-by: Helm
+  namespace: my-namespace
 spec:
   replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-uptime-kuma
       app.kubernetes.io/name: uptime-kuma
-      app.kubernetes.io/instance: my-uptime-kuma
   strategy:
     type: Recreate
@@ -20,45 +21,61 @@
     metadata:
       labels:
+        app.kubernetes.io/instance: my-uptime-kuma
         app.kubernetes.io/name: uptime-kuma
-        app.kubernetes.io/instance: my-uptime-kuma
     spec:
       automountServiceAccountToken: false
-      serviceAccountName: default
-      securityContext: {}
       containers:
-      - name: uptime-kuma
-        securityContext: {}
-        image: louislam/uptime-kuma:1.23.13-debian
-        imagePullPolicy: IfNotPresent
-        env:
+      - env:
         - name: UPTIME_KUMA_PORT
           value: '3001'
-        ports:
-        - name: http
-          containerPort: 3001
-          protocol: TCP
-        volumeMounts:
-        - mountPath: /app/data
-          name: storage
+        image: louislam/uptime-kuma@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
         livenessProbe:
-          initialDelaySeconds: 180
-          periodSeconds: 10
-          timeoutSeconds: 2
-          failureThreshold: 3
-          successThreshold: 1
           exec:
             command:
             - extra/healthcheck
+          failureThreshold: 3
+          initialDelaySeconds: 180
+          periodSeconds: 10
+          successThreshold: 1
+          timeoutSeconds: 2
+        name: uptime-kuma
+        ports:
+        - containerPort: 3001
+          name: http
+          protocol: TCP
         readinessProbe:
-          initialDelaySeconds: 10
-          periodSeconds: 10
-          timeoutSeconds: 1
           failureThreshold: 3
-          successThreshold: 1
           httpGet:
             path: /
             port: 3001
             scheme: HTTP
-        resources: {}
+          initialDelaySeconds: 10
+          periodSeconds: 10
+          successThreshold: 1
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
+          runAsNonRoot: true
+          runAsUser: 1000
+        volumeMounts:
+        - mountPath: /app/data
+          name: storage
+      securityContext:
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: default
       volumes:
       - name: storage
```

# case_099 · Deployment `my-ambassador-redis`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,30 +2,59 @@
 kind: Deployment
 metadata:
-  name: my-ambassador-redis
-  namespace: default
+  annotations: {}
   labels:
+    app.kubernetes.io/instance: my-ambassador
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: my-ambassador-redis
     app.kubernetes.io/part-of: my-ambassador
     helm.sh/chart: ambassador-6.9.5
-    app.kubernetes.io/instance: my-ambassador
-    app.kubernetes.io/managed-by: Helm
     product: aes
-  annotations: {}
+  name: my-ambassador-redis
+  namespace: custom-namespace
 spec:
   replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-ambassador
       app.kubernetes.io/name: my-ambassador-redis
-      app.kubernetes.io/instance: my-ambassador
   template:
     metadata:
       labels:
+        app.kubernetes.io/instance: my-ambassador
         app.kubernetes.io/name: my-ambassador-redis
-        app.kubernetes.io/instance: my-ambassador
     spec:
+      automountServiceAccountToken: false
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 1000
+        seccompProfile:
+          type: RuntimeDefault
       containers:
-      - name: redis
-        image: redis:5.0.1
-        imagePullPolicy: IfNotPresent
-        resources: {}
+      - image: redis@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+        imagePullPolicy: Always
+        name: redis
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 6379
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 6379
+          initialDelaySeconds: 30
+          periodSeconds: 10
       restartPolicy: Always
```

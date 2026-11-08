# case_148 · Deployment `my-dask-scheduler`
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
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,11 +2,12 @@
 kind: Deployment
 metadata:
-  name: my-dask-scheduler
   labels:
     app: dask
+    chart: dask-2024.1.1
+    component: scheduler
     heritage: Helm
     release: my-dask
-    chart: dask-2024.1.1
-    component: scheduler
+  name: my-dask-scheduler
+  namespace: my-namespace
 spec:
   replicas: 1
@@ -14,6 +15,6 @@
     matchLabels:
       app: dask
+      component: scheduler
       release: my-dask
-      component: scheduler
   strategy:
     type: RollingUpdate
@@ -22,16 +23,47 @@
       labels:
         app: dask
+        component: scheduler
         release: my-dask
-        component: scheduler
     spec:
+      securityContext:
+        runAsUser: 1000
+        runAsNonRoot: true
+        seccompProfile:
+          type: RuntimeDefault
+      automountServiceAccountToken: false
       containers:
-      - name: my-dask-scheduler
-        image: ghcr.io/dask/dask:2024.1.0
-        imagePullPolicy: IfNotPresent
-        args:
+      - args:
         - dask-scheduler
         - --port=8786
         - --dashboard-address=:8787
+        image: ghcr.io/dask/dask@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        name: my-dask-scheduler
         ports:
         - containerPort: 8786
         - containerPort: 8787
+        securityContext:
+          allowPrivilegeEscalation: false
+          readOnlyRootFilesystem: true
+          capabilities:
+            drop:
+            - ALL
+        resources:
+          requests:
+            memory: 256Mi
+            cpu: 500m
+          limits:
+            memory: 512Mi
+            cpu: '1'
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8786
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        readinessProbe:
+          httpGet:
+            path: /ready
+            port: 8786
+          initialDelaySeconds: 30
+          periodSeconds: 10
```

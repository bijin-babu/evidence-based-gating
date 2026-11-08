# case_078 · Deployment `jaeger`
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
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -3,10 +3,10 @@
 metadata:
   labels:
-    linkerd.io/extension: jaeger
     app.kubernetes.io/name: jaeger
     app.kubernetes.io/part-of: Linkerd
     component: jaeger
+    linkerd.io/extension: jaeger
   name: jaeger
-  namespace: default
+  namespace: jaeger
 spec:
   replicas: 1
@@ -17,20 +17,18 @@
     metadata:
       annotations:
+        cluster-autoscaler.kubernetes.io/safe-to-evict: 'true'
+        config.linkerd.io/proxy-await: enabled
         linkerd.io/inject: enabled
-        config.linkerd.io/proxy-await: enabled
         prometheus.io/path: /metrics
         prometheus.io/port: '14269'
         prometheus.io/scrape: 'true'
-        cluster-autoscaler.kubernetes.io/safe-to-evict: 'true'
       labels:
+        component: jaeger
         linkerd.io/extension: jaeger
-        component: jaeger
     spec:
-      nodeSelector:
-        kubernetes.io/os: linux
       containers:
       - args:
         - --query.base-path=/jaeger
-        image: jaegertracing/all-in-one:1.31
+        image: jaegertracing/all-in-one@sha256:<image-digest>
         imagePullPolicy: Always
         name: jaeger
@@ -44,5 +42,11 @@
         - containerPort: 16686
           name: ui
-        resources: null
+        resources:
+          requests:
+            cpu: 100m
+            memory: 256Mi
+          limits:
+            cpu: 500m
+            memory: 512Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -52,10 +56,26 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 2103
+          runAsUser: 10001
           seccompProfile:
             type: RuntimeDefault
+        livenessProbe:
+          httpGet:
+            path: /jaeger/health
+            port: 14269
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        readinessProbe:
+          httpGet:
+            path: /jaeger/health
+            port: 14269
+          initialDelaySeconds: 30
+          periodSeconds: 10
       dnsPolicy: ClusterFirst
+      nodeSelector:
+        kubernetes.io/os: linux
       securityContext:
         seccompProfile:
           type: RuntimeDefault
+        runAsUser: 10001
       serviceAccountName: jaeger
+      automountServiceAccountToken: false
```

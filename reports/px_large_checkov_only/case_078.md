# case_078 · Deployment `jaeger`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 11 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 11 | checkov 11 | False |
| 1 | 1 | checkov 1 | True |
| 2 | 1 | checkov 1 | False |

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
+  namespace: linkerd
 spec:
   replicas: 1
@@ -17,21 +17,26 @@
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
+      automountServiceAccountToken: false
       containers:
       - args:
         - --query.base-path=/jaeger
-        image: jaegertracing/all-in-one:1.31
+        image: jaegertracing/all-in-one@sha256:<IMAGE_DIGEST>
         imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /
+            port: 16686
+          initialDelaySeconds: 30
+          periodSeconds: 10
         name: jaeger
         ports:
@@ -44,5 +49,17 @@
         - containerPort: 16686
           name: ui
-        resources: null
+        readinessProbe:
+          httpGet:
+            path: /
+            port: 16686
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 100m
+            memory: 256Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -52,8 +69,10 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 2103
+          runAsUser: 10001
           seccompProfile:
             type: RuntimeDefault
       dnsPolicy: ClusterFirst
+      nodeSelector:
+        kubernetes.io/os: linux
       securityContext:
         seccompProfile:
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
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
+  namespace: linkerd
 spec:
   replicas: 1
@@ -17,20 +17,19 @@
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
+      automountServiceAccountToken: false
       containers:
       - args:
         - --query.base-path=/jaeger
-        image: jaegertracing/all-in-one:1.31
+        image: jaegertracing/all-in-one@sha256:<IMAGE_DIGEST>
         imagePullPolicy: Always
         name: jaeger
@@ -44,5 +43,11 @@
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
@@ -52,8 +57,22 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 2103
+          runAsUser: 10001
           seccompProfile:
             type: RuntimeDefault
+        readinessProbe:
+          httpGet:
+            path: /
+            port: 16686
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        livenessProbe:
+          httpGet:
+            path: /
+            port: 16686
+          initialDelaySeconds: 30
+          periodSeconds: 10
       dnsPolicy: ClusterFirst
+      nodeSelector:
+        kubernetes.io/os: linux
       securityContext:
         seccompProfile:
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -33,4 +33,10 @@
         image: jaegertracing/all-in-one@sha256:<IMAGE_DIGEST>
         imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /
+            port: 16686
+          initialDelaySeconds: 30
+          periodSeconds: 10
         name: jaeger
         ports:
@@ -43,11 +49,17 @@
         - containerPort: 16686
           name: ui
+        readinessProbe:
+          httpGet:
+            path: /
+            port: 16686
+          initialDelaySeconds: 30
+          periodSeconds: 10
         resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
           requests:
             cpu: 100m
             memory: 256Mi
-          limits:
-            cpu: 500m
-            memory: 512Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -60,16 +72,4 @@
           seccompProfile:
             type: RuntimeDefault
-        readinessProbe:
-          httpGet:
-            path: /
-            port: 16686
-          initialDelaySeconds: 30
-          periodSeconds: 10
-        livenessProbe:
-          httpGet:
-            path: /
-            port: 16686
-          initialDelaySeconds: 30
-          periodSeconds: 10
       dnsPolicy: ClusterFirst
       nodeSelector:
```
</details>

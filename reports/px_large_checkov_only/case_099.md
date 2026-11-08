# case_099 · Deployment `my-ambassador-redis`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 18 | checkov 18 | False |
| 1 | 2 | checkov 2 | True |
| 2 | 1 | checkov 1 | True |
| 3 | 1 | checkov 1 | False |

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
@@ -2,30 +2,57 @@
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
+  namespace: my-namespace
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
       containers:
-      - name: redis
-        image: redis:5.0.1
-        imagePullPolicy: IfNotPresent
-        resources: {}
+      - image: redis:5.0.1@sha256:<image-digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          initialDelaySeconds: 5
+          periodSeconds: 10
+          tcpSocket:
+            port: 6379
+        name: redis
+        readinessProbe:
+          initialDelaySeconds: 5
+          periodSeconds: 10
+          tcpSocket:
+            port: 6379
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
       restartPolicy: Always
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,30 +2,57 @@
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
+  namespace: my-namespace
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
+      securityContext:
+        runAsUser: 1000
+        runAsNonRoot: true
+        seccompProfile:
+          type: RuntimeDefault
+      automountServiceAccountToken: false
       containers:
-      - name: redis
-        image: redis:5.0.1
-        imagePullPolicy: IfNotPresent
-        resources: {}
+      - image: redis:5.0.1@sha256:<image-digest>
+        imagePullPolicy: Always
+        name: redis
+        securityContext:
+          capabilities:
+            drop:
+            - ALL
+          allowPrivilegeEscalation: false
+          readOnlyRootFilesystem: true
+          runAsUser: 1000
+          runAsNonRoot: true
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+        readinessProbe:
+          tcpSocket:
+            port: 6379
+          initialDelaySeconds: 5
+          periodSeconds: 10
+        livenessProbe:
+          tcpSocket:
+            port: 6379
+          initialDelaySeconds: 5
+          periodSeconds: 10
       restartPolicy: Always
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -24,35 +24,35 @@
         app.kubernetes.io/name: my-ambassador-redis
     spec:
-      securityContext:
-        runAsUser: 1000
-        runAsNonRoot: true
-        seccompProfile:
-          type: RuntimeDefault
       automountServiceAccountToken: false
       containers:
       - image: redis:5.0.1@sha256:<image-digest>
         imagePullPolicy: Always
+        livenessProbe:
+          initialDelaySeconds: 5
+          periodSeconds: 10
+          tcpSocket:
+            port: 6379
         name: redis
-        securityContext:
-          capabilities:
-            drop:
-            - ALL
-          allowPrivilegeEscalation: false
-          readOnlyRootFilesystem: true
-          runAsUser: 1000
-          runAsNonRoot: true
+        readinessProbe:
+          initialDelaySeconds: 5
+          periodSeconds: 10
+          tcpSocket:
+            port: 6379
         resources:
           limits:
             cpu: 500m
             memory: 512Mi
-        readinessProbe:
-          tcpSocket:
-            port: 6379
-          initialDelaySeconds: 5
-          periodSeconds: 10
-        livenessProbe:
-          tcpSocket:
-            port: 6379
-          initialDelaySeconds: 5
-          periodSeconds: 10
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
       restartPolicy: Always
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>

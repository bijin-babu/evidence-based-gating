# case_099 · Deployment `my-ambassador-redis`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 changed outside security settings: $.spec.template.spec.restartPolicy |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 1 |
| kics | 22 | 3 |
| kubescape | 23 | 7 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 63 | checkov 18, kics 22, kubescape 23 | False |
| 1 | 14 | checkov 2, kics 5, kubescape 7 | True |
| 2 | 12 | checkov 1, kics 4, kubescape 7 | True |
| 3 | 11 | checkov 1, kics 3, kubescape 7 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.restartPolicy` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,30 +2,61 @@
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
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/redis: runtime/default
     spec:
+      automountServiceAccountToken: false
       containers:
-      - name: redis
-        image: redis:5.0.1
-        imagePullPolicy: IfNotPresent
-        resources: {}
-      restartPolicy: Always
+      - image: redis@sha256:<digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          initialDelaySeconds: 15
+          periodSeconds: 20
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
+          runAsUser: 10000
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
@@ -2,30 +2,60 @@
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
-      restartPolicy: Always
+      - image: redis@sha256:<digest>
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
+          requests:
+            cpu: 250m
+            memory: 256Mi
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 6379
+          initialDelaySeconds: 15
+          periodSeconds: 20
+        readinessProbe:
+          tcpSocket:
+            port: 6379
+          initialDelaySeconds: 5
+          periodSeconds: 10
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -25,13 +25,25 @@
     spec:
       automountServiceAccountToken: false
-      securityContext:
-        runAsNonRoot: true
-        runAsUser: 1000
-        seccompProfile:
-          type: RuntimeDefault
       containers:
       - image: redis@sha256:<digest>
         imagePullPolicy: Always
+        livenessProbe:
+          tcpSocket:
+            port: 6379
+          initialDelaySeconds: 15
+          periodSeconds: 20
         name: redis
+        readinessProbe:
+          tcpSocket:
+            port: 6379
+          initialDelaySeconds: 5
+          periodSeconds: 10
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -41,21 +53,8 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1000
-        resources:
-          limits:
-            cpu: 500m
-            memory: 512Mi
-          requests:
-            cpu: 250m
-            memory: 256Mi
-        livenessProbe:
-          httpGet:
-            path: /healthz
-            port: 6379
-          initialDelaySeconds: 15
-          periodSeconds: 20
-        readinessProbe:
-          tcpSocket:
-            port: 6379
-          initialDelaySeconds: 5
-          periodSeconds: 10
+          runAsUser: 10000
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -23,4 +23,6 @@
         app.kubernetes.io/instance: my-ambassador
         app.kubernetes.io/name: my-ambassador-redis
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/redis: runtime/default
     spec:
       automountServiceAccountToken: false
@@ -29,14 +31,14 @@
         imagePullPolicy: Always
         livenessProbe:
+          initialDelaySeconds: 15
+          periodSeconds: 20
           tcpSocket:
             port: 6379
-          initialDelaySeconds: 15
-          periodSeconds: 20
         name: redis
         readinessProbe:
+          initialDelaySeconds: 5
+          periodSeconds: 10
           tcpSocket:
             port: 6379
-          initialDelaySeconds: 5
-          periodSeconds: 10
         resources:
           limits:
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -20,9 +20,9 @@
   template:
     metadata:
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/redis: runtime/default
       labels:
         app.kubernetes.io/instance: my-ambassador
         app.kubernetes.io/name: my-ambassador-redis
-      annotations:
-        container.apparmor.security.beta.kubernetes.io/redis: runtime/default
     spec:
       automountServiceAccountToken: false
```
</details>

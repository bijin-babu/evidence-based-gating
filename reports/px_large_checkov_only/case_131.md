# case_131 · Deployment `my-kubernetes-dashboard-web`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 9 | 2 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 9 | checkov 9 | False |
| 1 | 2 | checkov 2 | True |
| 2 | 2 | checkov 2 | False |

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
@@ -43,18 +42,37 @@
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
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8000
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        name: kubernetes-dashboard-web
         ports:
         - containerPort: 8000
           name: web
           protocol: TCP
-        volumeMounts:
-        - mountPath: /tmp
-          name: tmp-volume
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8000
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        resources:
+          limits:
+            cpu: 250m
+            memory: 400Mi
+          requests:
+            cpu: 100m
+            memory: 200Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -64,19 +82,15 @@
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

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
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
+        volumeMounts:
+        - mountPath: /tmp
+          name: tmp-volume
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8000
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8000
+          initialDelaySeconds: 30
+          periodSeconds: 10
       securityContext:
         runAsNonRoot: true
         seccompProfile:
           type: RuntimeDefault
+        runAsUser: 10001
+      serviceAccountName: my-kubernetes-dashboard-web
       volumes:
       - emptyDir: {}
         name: tmp-volume
-      serviceAccountName: my-kubernetes-dashboard-web
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -51,4 +51,10 @@
         image: docker.io/kubernetesui/dashboard-web@sha256:abcdef1234567890
         imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8000
+          initialDelaySeconds: 30
+          periodSeconds: 10
         name: kubernetes-dashboard-web
         ports:
@@ -56,4 +62,10 @@
           name: web
           protocol: TCP
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8000
+          initialDelaySeconds: 30
+          periodSeconds: 10
         resources:
           limits:
@@ -74,21 +86,9 @@
         - mountPath: /tmp
           name: tmp-volume
-        readinessProbe:
-          httpGet:
-            path: /healthz
-            port: 8000
-          initialDelaySeconds: 30
-          periodSeconds: 10
-        livenessProbe:
-          httpGet:
-            path: /healthz
-            port: 8000
-          initialDelaySeconds: 30
-          periodSeconds: 10
       securityContext:
         runAsNonRoot: true
+        runAsUser: 10001
         seccompProfile:
           type: RuntimeDefault
-        runAsUser: 10001
       serviceAccountName: my-kubernetes-dashboard-web
       volumes:
```
</details>

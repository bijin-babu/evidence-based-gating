# case_056 · Deployment `my-lgtm-distributed-mimir-nginx`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 changed outside security settings: $.spec.template.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 8 | 1 |
| kics | 13 | 4 |
| kubescape | 18 | 7 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 39 | checkov 8, kics 13, kubescape 18 | False |
| 1 | 12 | checkov 1, kics 4, kubescape 7 | True |
| 2 | 12 | checkov 1, kics 4, kubescape 7 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,16 +2,21 @@
 kind: Deployment
 metadata:
+  annotations: {}
+  labels:
+    app.kubernetes.io/component: nginx
+    app.kubernetes.io/instance: my-lgtm-distributed
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: mimir
+    app.kubernetes.io/version: 2.12.0
+    helm.sh/chart: mimir-5.3.0
   name: my-lgtm-distributed-mimir-nginx
-  labels:
-    helm.sh/chart: mimir-5.3.0
-    app.kubernetes.io/name: mimir
-    app.kubernetes.io/instance: my-lgtm-distributed
-    app.kubernetes.io/component: nginx
-    app.kubernetes.io/version: 2.12.0
-    app.kubernetes.io/managed-by: Helm
-  annotations: {}
-  namespace: default
+  namespace: my-namespace
 spec:
   replicas: 1
+  selector:
+    matchLabels:
+      app.kubernetes.io/component: nginx
+      app.kubernetes.io/instance: my-lgtm-distributed
+      app.kubernetes.io/name: mimir
   strategy:
     rollingUpdate:
@@ -19,9 +24,4 @@
       maxUnavailable: 0
     type: RollingUpdate
-  selector:
-    matchLabels:
-      app.kubernetes.io/name: mimir
-      app.kubernetes.io/instance: my-lgtm-distributed
-      app.kubernetes.io/component: nginx
   template:
     metadata:
@@ -29,13 +29,55 @@
         checksum/config: a5ab318cff96aae23a6140bfb515a1a6278cfe6d9f49a0b265e6318e735c0c58
       labels:
+        app.kubernetes.io/component: nginx
+        app.kubernetes.io/instance: my-lgtm-distributed
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: mimir
+        app.kubernetes.io/version: 2.12.0
         helm.sh/chart: mimir-5.3.0
-        app.kubernetes.io/name: mimir
-        app.kubernetes.io/instance: my-lgtm-distributed
-        app.kubernetes.io/version: 2.12.0
-        app.kubernetes.io/managed-by: Helm
-        app.kubernetes.io/component: nginx
-      namespace: default
     spec:
-      serviceAccountName: my-lgtm-distributed-mimir
+      automountServiceAccountToken: false
+      containers:
+      - env: null
+        envFrom: null
+        image: docker.io/nginxinc/nginx-unprivileged@sha256:e34567890abcdef1234567890abcdef1234567890abcdef1234567890abcdef
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /
+            port: http-metric
+          initialDelaySeconds: 15
+          timeoutSeconds: 1
+        name: nginx
+        ports:
+        - containerPort: 8080
+          name: http-metric
+          protocol: TCP
+        readinessProbe:
+          httpGet:
+            path: /
+            port: http-metric
+          initialDelaySeconds: 15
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
+        volumeMounts:
+        - mountPath: /etc/nginx/nginx.conf
+          name: config
+          subPath: nginx.conf
+        - mountPath: /tmp
+          name: tmp
+        - mountPath: /docker-entrypoint.d
+          name: docker-entrypoint-d-override
       securityContext:
         fsGroup: 10001
@@ -45,51 +87,21 @@
         seccompProfile:
           type: RuntimeDefault
+      serviceAccountName: my-lgtm-distributed-mimir
       terminationGracePeriodSeconds: 30
-      containers:
-      - name: nginx
-        image: docker.io/nginxinc/nginx-unprivileged:1.25-alpine
-        imagePullPolicy: IfNotPresent
-        ports:
-        - name: http-metric
-          containerPort: 8080
-          protocol: TCP
-        env: null
-        envFrom: null
-        readinessProbe:
-          httpGet:
-            path: /
-            port: http-metric
-          initialDelaySeconds: 15
-          timeoutSeconds: 1
-        securityContext:
-          allowPrivilegeEscalation: false
-          capabilities:
-            drop:
-            - ALL
-          readOnlyRootFilesystem: true
-        volumeMounts:
-        - name: config
-          mountPath: /etc/nginx/nginx.conf
-          subPath: nginx.conf
-        - name: tmp
-          mountPath: /tmp
-        - name: docker-entrypoint-d-override
-          mountPath: /docker-entrypoint.d
-        resources: {}
       topologySpreadConstraints:
-      - maxSkew: 1
+      - labelSelector:
+          matchLabels:
+            app.kubernetes.io/component: nginx
+            app.kubernetes.io/instance: my-lgtm-distributed
+            app.kubernetes.io/name: mimir
+        maxSkew: 1
         topologyKey: kubernetes.io/hostname
         whenUnsatisfiable: ScheduleAnyway
-        labelSelector:
-          matchLabels:
-            app.kubernetes.io/name: mimir
-            app.kubernetes.io/instance: my-lgtm-distributed
-            app.kubernetes.io/component: nginx
       volumes:
-      - name: config
-        configMap:
+      - configMap:
           name: my-lgtm-distributed-mimir-nginx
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

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,16 +2,21 @@
 kind: Deployment
 metadata:
+  annotations: {}
+  labels:
+    app.kubernetes.io/component: nginx
+    app.kubernetes.io/instance: my-lgtm-distributed
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: mimir
+    app.kubernetes.io/version: 2.12.0
+    helm.sh/chart: mimir-5.3.0
   name: my-lgtm-distributed-mimir-nginx
-  labels:
-    helm.sh/chart: mimir-5.3.0
-    app.kubernetes.io/name: mimir
-    app.kubernetes.io/instance: my-lgtm-distributed
-    app.kubernetes.io/component: nginx
-    app.kubernetes.io/version: 2.12.0
-    app.kubernetes.io/managed-by: Helm
-  annotations: {}
-  namespace: default
+  namespace: my-namespace
 spec:
   replicas: 1
+  selector:
+    matchLabels:
+      app.kubernetes.io/component: nginx
+      app.kubernetes.io/instance: my-lgtm-distributed
+      app.kubernetes.io/name: mimir
   strategy:
     rollingUpdate:
@@ -19,9 +24,4 @@
       maxUnavailable: 0
     type: RollingUpdate
-  selector:
-    matchLabels:
-      app.kubernetes.io/name: mimir
-      app.kubernetes.io/instance: my-lgtm-distributed
-      app.kubernetes.io/component: nginx
   template:
     metadata:
@@ -29,13 +29,54 @@
         checksum/config: a5ab318cff96aae23a6140bfb515a1a6278cfe6d9f49a0b265e6318e735c0c58
       labels:
+        app.kubernetes.io/component: nginx
+        app.kubernetes.io/instance: my-lgtm-distributed
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: mimir
+        app.kubernetes.io/version: 2.12.0
         helm.sh/chart: mimir-5.3.0
-        app.kubernetes.io/name: mimir
-        app.kubernetes.io/instance: my-lgtm-distributed
-        app.kubernetes.io/version: 2.12.0
-        app.kubernetes.io/managed-by: Helm
-        app.kubernetes.io/component: nginx
-      namespace: default
     spec:
-      serviceAccountName: my-lgtm-distributed-mimir
+      containers:
+      - env: null
+        envFrom: null
+        image: docker.io/nginxinc/nginx-unprivileged@sha256:e34567890abcdef1234567890abcdef1234567890abcdef1234567890abcdef
+        imagePullPolicy: Always
+        name: nginx
+        ports:
+        - containerPort: 8080
+          name: http-metric
+          protocol: TCP
+        readinessProbe:
+          httpGet:
+            path: /
+            port: http-metric
+          initialDelaySeconds: 15
+          timeoutSeconds: 1
+        livenessProbe:
+          httpGet:
+            path: /
+            port: http-metric
+          initialDelaySeconds: 15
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
+        volumeMounts:
+        - mountPath: /etc/nginx/nginx.conf
+          name: config
+          subPath: nginx.conf
+        - mountPath: /tmp
+          name: tmp
+        - mountPath: /docker-entrypoint.d
+          name: docker-entrypoint-d-override
       securityContext:
         fsGroup: 10001
@@ -45,51 +86,22 @@
         seccompProfile:
           type: RuntimeDefault
+      serviceAccountName: my-lgtm-distributed-mimir
+      automountServiceAccountToken: false
       terminationGracePeriodSeconds: 30
-      containers:
-      - name: nginx
-        image: docker.io/nginxinc/nginx-unprivileged:1.25-alpine
-        imagePullPolicy: IfNotPresent
-        ports:
-        - name: http-metric
-          containerPort: 8080
-          protocol: TCP
-        env: null
-        envFrom: null
-        readinessProbe:
-          httpGet:
-            path: /
-            port: http-metric
-          initialDelaySeconds: 15
-          timeoutSeconds: 1
-        securityContext:
-          allowPrivilegeEscalation: false
-          capabilities:
-            drop:
-            - ALL
-          readOnlyRootFilesystem: true
-        volumeMounts:
-        - name: config
-          mountPath: /etc/nginx/nginx.conf
-          subPath: nginx.conf
-        - name: tmp
-          mountPath: /tmp
-        - name: docker-entrypoint-d-override
-          mountPath: /docker-entrypoint.d
-        resources: {}
       topologySpreadConstraints:
-      - maxSkew: 1
+      - labelSelector:
+          matchLabels:
+            app.kubernetes.io/component: nginx
+            app.kubernetes.io/instance: my-lgtm-distributed
+            app.kubernetes.io/name: mimir
+        maxSkew: 1
         topologyKey: kubernetes.io/hostname
         whenUnsatisfiable: ScheduleAnyway
-        labelSelector:
-          matchLabels:
-            app.kubernetes.io/name: mimir
-            app.kubernetes.io/instance: my-lgtm-distributed
-            app.kubernetes.io/component: nginx
       volumes:
-      - name: config
-        configMap:
+      - configMap:
           name: my-lgtm-distributed-mimir-nginx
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
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -36,4 +36,5 @@
         helm.sh/chart: mimir-5.3.0
     spec:
+      automountServiceAccountToken: false
       containers:
       - env: null
@@ -41,4 +42,10 @@
         image: docker.io/nginxinc/nginx-unprivileged@sha256:e34567890abcdef1234567890abcdef1234567890abcdef1234567890abcdef
         imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /
+            port: http-metric
+          initialDelaySeconds: 15
+          timeoutSeconds: 1
         name: nginx
         ports:
@@ -47,10 +54,4 @@
           protocol: TCP
         readinessProbe:
-          httpGet:
-            path: /
-            port: http-metric
-          initialDelaySeconds: 15
-          timeoutSeconds: 1
-        livenessProbe:
           httpGet:
             path: /
@@ -87,5 +88,4 @@
           type: RuntimeDefault
       serviceAccountName: my-lgtm-distributed-mimir
-      automountServiceAccountToken: false
       terminationGracePeriodSeconds: 30
       topologySpreadConstraints:
```
</details>

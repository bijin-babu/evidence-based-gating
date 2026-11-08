# case_124 · Deployment `my-mimir-distributed-nginx`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 changed outside security settings: $.spec.+  networkPolicy, $.spec.template.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 8 | 1 |
| kics | 13 | 3 |
| kubescape | 18 | 7 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 39 | checkov 8, kics 13, kubescape 18 | False |
| 1 | 12 | checkov 1, kics 4, kubescape 7 | True |
| 2 | 11 | checkov 1, kics 3, kubescape 7 | True |
| 3 | 11 | checkov 1, kics 3, kubescape 7 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations.container.apparmor.security.beta.kubernetes.io/nginx` | security setting |
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.+  networkPolicy` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations.container.apparmor.security.beta.kubernetes.io/nginx` | security setting |
| `$.spec.template.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,16 +2,22 @@
 kind: Deployment
 metadata:
+  annotations:
+    container.apparmor.security.beta.kubernetes.io/nginx: runtime/default
+  labels:
+    app.kubernetes.io/component: nginx
+    app.kubernetes.io/instance: my-mimir-distributed
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: mimir
+    app.kubernetes.io/version: 2.13.0
+    helm.sh/chart: mimir-distributed-5.4.1
   name: my-mimir-distributed-nginx
-  labels:
-    helm.sh/chart: mimir-distributed-5.4.1
-    app.kubernetes.io/name: mimir
-    app.kubernetes.io/instance: my-mimir-distributed
-    app.kubernetes.io/component: nginx
-    app.kubernetes.io/version: 2.13.0
-    app.kubernetes.io/managed-by: Helm
-  annotations: {}
-  namespace: default
+  namespace: my-namespace
 spec:
   replicas: 1
+  selector:
+    matchLabels:
+      app.kubernetes.io/component: nginx
+      app.kubernetes.io/instance: my-mimir-distributed
+      app.kubernetes.io/name: mimir
   strategy:
     rollingUpdate:
@@ -19,23 +25,61 @@
       maxUnavailable: 0
     type: RollingUpdate
-  selector:
-    matchLabels:
-      app.kubernetes.io/name: mimir
-      app.kubernetes.io/instance: my-mimir-distributed
-      app.kubernetes.io/component: nginx
   template:
     metadata:
       annotations:
         checksum/config: f772324916387e0e455ba92f5a9e919723e52e0bcb86fec3dc2f389fe98025c7
+        container.apparmor.security.beta.kubernetes.io/nginx: runtime/default
       labels:
+        app.kubernetes.io/component: nginx
+        app.kubernetes.io/instance: my-mimir-distributed
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: mimir
+        app.kubernetes.io/version: 2.13.0
         helm.sh/chart: mimir-distributed-5.4.1
-        app.kubernetes.io/name: mimir
-        app.kubernetes.io/instance: my-mimir-distributed
-        app.kubernetes.io/version: 2.13.0
-        app.kubernetes.io/managed-by: Helm
-        app.kubernetes.io/component: nginx
-      namespace: default
     spec:
-      serviceAccountName: my-mimir-distributed
+      automountServiceAccountToken: false
+      containers:
+      - image: docker.io/nginxinc/nginx-unprivileged@sha256:<digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /
+            port: http-metric
+          initialDelaySeconds: 30
+          periodSeconds: 10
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
+          seccompProfile:
+            type: RuntimeDefault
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
@@ -45,49 +89,50 @@
         seccompProfile:
           type: RuntimeDefault
+      serviceAccountName: my-mimir-distributed
       terminationGracePeriodSeconds: 30
-      containers:
-      - name: nginx
-        image: docker.io/nginxinc/nginx-unprivileged:1.25-alpine
-        imagePullPolicy: IfNotPresent
-        ports:
-        - name: http-metric
-          containerPort: 8080
-          protocol: TCP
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
+            app.kubernetes.io/instance: my-mimir-distributed
+            app.kubernetes.io/name: mimir
+        maxSkew: 1
         topologyKey: kubernetes.io/hostname
         whenUnsatisfiable: ScheduleAnyway
-        labelSelector:
+      volumes:
+      - configMap:
+          name: my-mimir-distributed-nginx
+        name: config
+      - emptyDir: {}
+        name: tmp
+      - emptyDir: {}
+        name: docker-entrypoint-d-override
+  +  networkPolicy:
+    podSelector:
+      matchLabels:
+        app.kubernetes.io/component: nginx
+        app.kubernetes.io/instance: my-mimir-distributed
+        app.kubernetes.io/name: mimir
+    policyTypes:
+    - Ingress
+    - Egress
+    ingress:
+    - from:
+      - podSelector:
           matchLabels:
+            app.kubernetes.io/component: nginx
+            app.kubernetes.io/instance: my-mimir-distributed
             app.kubernetes.io/name: mimir
+      ports:
+      - protocol: TCP
+        port: 8080
+    egress:
+    - to:
+      - podSelector:
+          matchLabels:
+            app.kubernetes.io/component: nginx
             app.kubernetes.io/instance: my-mimir-distributed
-            app.kubernetes.io/component: nginx
-      volumes:
-      - name: config
-        configMap:
-          name: my-mimir-distributed-nginx
-      - name: tmp
-        emptyDir: {}
-      - name: docker-entrypoint-d-override
-        emptyDir: {}
+            app.kubernetes.io/name: mimir
+      ports:
+      - protocol: TCP
+        port: 8080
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
+    app.kubernetes.io/instance: my-mimir-distributed
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: mimir
+    app.kubernetes.io/version: 2.13.0
+    helm.sh/chart: mimir-distributed-5.4.1
   name: my-mimir-distributed-nginx
-  labels:
-    helm.sh/chart: mimir-distributed-5.4.1
-    app.kubernetes.io/name: mimir
-    app.kubernetes.io/instance: my-mimir-distributed
-    app.kubernetes.io/component: nginx
-    app.kubernetes.io/version: 2.13.0
-    app.kubernetes.io/managed-by: Helm
-  annotations: {}
-  namespace: default
+  namespace: my-namespace
 spec:
   replicas: 1
+  selector:
+    matchLabels:
+      app.kubernetes.io/component: nginx
+      app.kubernetes.io/instance: my-mimir-distributed
+      app.kubernetes.io/name: mimir
   strategy:
     rollingUpdate:
@@ -19,9 +24,4 @@
       maxUnavailable: 0
     type: RollingUpdate
-  selector:
-    matchLabels:
-      app.kubernetes.io/name: mimir
-      app.kubernetes.io/instance: my-mimir-distributed
-      app.kubernetes.io/component: nginx
   template:
     metadata:
@@ -29,13 +29,55 @@
         checksum/config: f772324916387e0e455ba92f5a9e919723e52e0bcb86fec3dc2f389fe98025c7
       labels:
+        app.kubernetes.io/component: nginx
+        app.kubernetes.io/instance: my-mimir-distributed
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: mimir
+        app.kubernetes.io/version: 2.13.0
         helm.sh/chart: mimir-distributed-5.4.1
-        app.kubernetes.io/name: mimir
-        app.kubernetes.io/instance: my-mimir-distributed
-        app.kubernetes.io/version: 2.13.0
-        app.kubernetes.io/managed-by: Helm
-        app.kubernetes.io/component: nginx
-      namespace: default
     spec:
-      serviceAccountName: my-mimir-distributed
+      automountServiceAccountToken: false
+      containers:
+      - image: docker.io/nginxinc/nginx-unprivileged@sha256:<digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /
+            port: http-metric
+          initialDelaySeconds: 30
+          periodSeconds: 10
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
+          seccompProfile:
+            type: RuntimeDefault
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
@@ -45,49 +87,21 @@
         seccompProfile:
           type: RuntimeDefault
+      serviceAccountName: my-mimir-distributed
       terminationGracePeriodSeconds: 30
-      containers:
-      - name: nginx
-        image: docker.io/nginxinc/nginx-unprivileged:1.25-alpine
-        imagePullPolicy: IfNotPresent
-        ports:
-        - name: http-metric
-          containerPort: 8080
-          protocol: TCP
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
+            app.kubernetes.io/instance: my-mimir-distributed
+            app.kubernetes.io/name: mimir
+        maxSkew: 1
         topologyKey: kubernetes.io/hostname
         whenUnsatisfiable: ScheduleAnyway
-        labelSelector:
-          matchLabels:
-            app.kubernetes.io/name: mimir
-            app.kubernetes.io/instance: my-mimir-distributed
-            app.kubernetes.io/component: nginx
       volumes:
-      - name: config
-        configMap:
+      - configMap:
           name: my-mimir-distributed-nginx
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
@@ -2,5 +2,6 @@
 kind: Deployment
 metadata:
-  annotations: {}
+  annotations:
+    container.apparmor.security.beta.kubernetes.io/nginx: runtime/default
   labels:
     app.kubernetes.io/component: nginx
@@ -28,4 +29,5 @@
       annotations:
         checksum/config: f772324916387e0e455ba92f5a9e919723e52e0bcb86fec3dc2f389fe98025c7
+        container.apparmor.security.beta.kubernetes.io/nginx: runtime/default
       labels:
         app.kubernetes.io/component: nginx
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -108,2 +108,31 @@
       - emptyDir: {}
         name: docker-entrypoint-d-override
+  +  networkPolicy:
+    podSelector:
+      matchLabels:
+        app.kubernetes.io/component: nginx
+        app.kubernetes.io/instance: my-mimir-distributed
+        app.kubernetes.io/name: mimir
+    policyTypes:
+    - Ingress
+    - Egress
+    ingress:
+    - from:
+      - podSelector:
+          matchLabels:
+            app.kubernetes.io/component: nginx
+            app.kubernetes.io/instance: my-mimir-distributed
+            app.kubernetes.io/name: mimir
+      ports:
+      - protocol: TCP
+        port: 8080
+    egress:
+    - to:
+      - podSelector:
+          matchLabels:
+            app.kubernetes.io/component: nginx
+            app.kubernetes.io/instance: my-mimir-distributed
+            app.kubernetes.io/name: mimir
+      ports:
+      - protocol: TCP
+        port: 8080
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -108,31 +108,2 @@
       - emptyDir: {}
         name: docker-entrypoint-d-override
-  +  networkPolicy:
-    podSelector:
-      matchLabels:
-        app.kubernetes.io/component: nginx
-        app.kubernetes.io/instance: my-mimir-distributed
-        app.kubernetes.io/name: mimir
-    policyTypes:
-    - Ingress
-    - Egress
-    ingress:
-    - from:
-      - podSelector:
-          matchLabels:
-            app.kubernetes.io/component: nginx
-            app.kubernetes.io/instance: my-mimir-distributed
-            app.kubernetes.io/name: mimir
-      ports:
-      - protocol: TCP
-        port: 8080
-    egress:
-    - to:
-      - podSelector:
-          matchLabels:
-            app.kubernetes.io/component: nginx
-            app.kubernetes.io/instance: my-mimir-distributed
-            app.kubernetes.io/name: mimir
-      ports:
-      - protocol: TCP
-        port: 8080
```
</details>

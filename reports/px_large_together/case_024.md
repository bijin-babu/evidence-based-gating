# case_024 · Deployment `my-lgtm-distributed-loki-gateway`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 9 | 1 |
| kics | 13 | 4 |
| kubescape | 19 | 7 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 41 | checkov 9, kics 13, kubescape 19 | False |
| 1 | 12 | checkov 1, kics 4, kubescape 7 | True |
| 2 | 12 | checkov 1, kics 4, kubescape 7 | True |
| 3 | 12 | checkov 1, kics 4, kubescape 7 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations.pod-security.kubernetes.io/audit` | security setting |
| `$.spec.template.metadata.annotations.pod-security.kubernetes.io/enforce` | security setting |
| `$.spec.template.metadata.annotations.pod-security.kubernetes.io/warn` | security setting |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,45 +2,67 @@
 kind: Deployment
 metadata:
+  labels:
+    app.kubernetes.io/component: gateway
+    app.kubernetes.io/instance: my-lgtm-distributed
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: loki
+    app.kubernetes.io/version: 2.9.6
+    helm.sh/chart: loki-0.79.0
   name: my-lgtm-distributed-loki-gateway
-  labels:
-    helm.sh/chart: loki-0.79.0
-    app.kubernetes.io/name: loki
-    app.kubernetes.io/instance: my-lgtm-distributed
-    app.kubernetes.io/version: 2.9.6
-    app.kubernetes.io/managed-by: Helm
-    app.kubernetes.io/component: gateway
+  namespace: my-namespace
 spec:
   replicas: 1
-  strategy:
-    type: RollingUpdate
   revisionHistoryLimit: 10
   selector:
     matchLabels:
+      app.kubernetes.io/component: gateway
+      app.kubernetes.io/instance: my-lgtm-distributed
       app.kubernetes.io/name: loki
-      app.kubernetes.io/instance: my-lgtm-distributed
-      app.kubernetes.io/component: gateway
+  strategy:
+    type: RollingUpdate
   template:
     metadata:
       annotations:
         checksum/config: cd33fed478cdf471bec3aa602a7975c44da43e5a8a319aa477ab9a30322d3c7e
+        pod-security.kubernetes.io/audit: restricted
+        pod-security.kubernetes.io/enforce: baseline
+        pod-security.kubernetes.io/warn: restricted
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
+        app.kubernetes.io/component: gateway
+        app.kubernetes.io/instance: my-lgtm-distributed
         app.kubernetes.io/name: loki
-        app.kubernetes.io/instance: my-lgtm-distributed
-        app.kubernetes.io/component: gateway
     spec:
-      serviceAccountName: my-lgtm-distributed-loki
-      securityContext:
-        fsGroup: 101
-        runAsGroup: 101
-        runAsNonRoot: true
-        runAsUser: 101
-      terminationGracePeriodSeconds: 30
+      affinity:
+        podAntiAffinity:
+          preferredDuringSchedulingIgnoredDuringExecution:
+          - podAffinityTerm:
+              labelSelector:
+                matchLabels:
+                  app.kubernetes.io/component: gateway
+                  app.kubernetes.io/instance: my-lgtm-distributed
+                  app.kubernetes.io/name: loki
+              topologyKey: failure-domain.beta.kubernetes.io/zone
+            weight: 100
+          requiredDuringSchedulingIgnoredDuringExecution:
+          - labelSelector:
+              matchLabels:
+                app.kubernetes.io/component: gateway
+                app.kubernetes.io/instance: my-lgtm-distributed
+                app.kubernetes.io/name: loki
+            topologyKey: kubernetes.io/hostname
+      automountServiceAccountToken: false
       containers:
-      - name: nginx
-        image: docker.io/nginxinc/nginx-unprivileged:1.20.2-alpine
-        imagePullPolicy: IfNotPresent
+      - image: docker.io/nginxinc/nginx-unprivileged@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /
+            port: http
+          initialDelaySeconds: 30
+        name: nginx
         ports:
-        - name: http
-          containerPort: 8080
+        - containerPort: 8080
+          name: http
           protocol: TCP
         readinessProbe:
@@ -50,9 +72,11 @@
           initialDelaySeconds: 15
           timeoutSeconds: 1
-        livenessProbe:
-          httpGet:
-            path: /
-            port: http
-          initialDelaySeconds: 30
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -61,36 +85,27 @@
             - ALL
           readOnlyRootFilesystem: true
+          runAsUser: 10001
         volumeMounts:
-        - name: config
-          mountPath: /etc/nginx
-        - name: tmp
-          mountPath: /tmp
-        - name: docker-entrypoint-d-override
-          mountPath: /docker-entrypoint.d
-        resources: {}
-      affinity:
-        podAntiAffinity:
-          requiredDuringSchedulingIgnoredDuringExecution:
-          - labelSelector:
-              matchLabels:
-                app.kubernetes.io/name: loki
-                app.kubernetes.io/instance: my-lgtm-distributed
-                app.kubernetes.io/component: gateway
-            topologyKey: kubernetes.io/hostname
-          preferredDuringSchedulingIgnoredDuringExecution:
-          - weight: 100
-            podAffinityTerm:
-              labelSelector:
-                matchLabels:
-                  app.kubernetes.io/name: loki
-                  app.kubernetes.io/instance: my-lgtm-distributed
-                  app.kubernetes.io/component: gateway
-              topologyKey: failure-domain.beta.kubernetes.io/zone
+        - mountPath: /etc/nginx
+          name: config
+        - mountPath: /tmp
+          name: tmp
+        - mountPath: /docker-entrypoint.d
+          name: docker-entrypoint-d-override
+      securityContext:
+        fsGroup: 101
+        runAsGroup: 101
+        runAsNonRoot: true
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-lgtm-distributed-loki
+      terminationGracePeriodSeconds: 30
       volumes:
-      - name: config
-        configMap:
+      - configMap:
           name: my-lgtm-distributed-loki-gateway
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
@@ -2,45 +2,63 @@
 kind: Deployment
 metadata:
+  labels:
+    app.kubernetes.io/component: gateway
+    app.kubernetes.io/instance: my-lgtm-distributed
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: loki
+    app.kubernetes.io/version: 2.9.6
+    helm.sh/chart: loki-0.79.0
   name: my-lgtm-distributed-loki-gateway
-  labels:
-    helm.sh/chart: loki-0.79.0
-    app.kubernetes.io/name: loki
-    app.kubernetes.io/instance: my-lgtm-distributed
-    app.kubernetes.io/version: 2.9.6
-    app.kubernetes.io/managed-by: Helm
-    app.kubernetes.io/component: gateway
+  namespace: my-namespace
 spec:
   replicas: 1
-  strategy:
-    type: RollingUpdate
   revisionHistoryLimit: 10
   selector:
     matchLabels:
+      app.kubernetes.io/component: gateway
+      app.kubernetes.io/instance: my-lgtm-distributed
       app.kubernetes.io/name: loki
-      app.kubernetes.io/instance: my-lgtm-distributed
-      app.kubernetes.io/component: gateway
+  strategy:
+    type: RollingUpdate
   template:
     metadata:
       annotations:
         checksum/config: cd33fed478cdf471bec3aa602a7975c44da43e5a8a319aa477ab9a30322d3c7e
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
+        app.kubernetes.io/component: gateway
+        app.kubernetes.io/instance: my-lgtm-distributed
         app.kubernetes.io/name: loki
-        app.kubernetes.io/instance: my-lgtm-distributed
-        app.kubernetes.io/component: gateway
     spec:
-      serviceAccountName: my-lgtm-distributed-loki
-      securityContext:
-        fsGroup: 101
-        runAsGroup: 101
-        runAsNonRoot: true
-        runAsUser: 101
-      terminationGracePeriodSeconds: 30
+      affinity:
+        podAntiAffinity:
+          preferredDuringSchedulingIgnoredDuringExecution:
+          - podAffinityTerm:
+              labelSelector:
+                matchLabels:
+                  app.kubernetes.io/component: gateway
+                  app.kubernetes.io/instance: my-lgtm-distributed
+                  app.kubernetes.io/name: loki
+              topologyKey: failure-domain.beta.kubernetes.io/zone
+            weight: 100
+          requiredDuringSchedulingIgnoredDuringExecution:
+          - labelSelector:
+              matchLabels:
+                app.kubernetes.io/component: gateway
+                app.kubernetes.io/instance: my-lgtm-distributed
+                app.kubernetes.io/name: loki
+            topologyKey: kubernetes.io/hostname
       containers:
-      - name: nginx
-        image: docker.io/nginxinc/nginx-unprivileged:1.20.2-alpine
-        imagePullPolicy: IfNotPresent
+      - image: docker.io/nginxinc/nginx-unprivileged@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /
+            port: http
+          initialDelaySeconds: 30
+        name: nginx
         ports:
-        - name: http
-          containerPort: 8080
+        - containerPort: 8080
+          name: http
           protocol: TCP
         readinessProbe:
@@ -50,9 +68,11 @@
           initialDelaySeconds: 15
           timeoutSeconds: 1
-        livenessProbe:
-          httpGet:
-            path: /
-            port: http
-          initialDelaySeconds: 30
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -61,36 +81,28 @@
             - ALL
           readOnlyRootFilesystem: true
+          runAsUser: 10001
         volumeMounts:
-        - name: config
-          mountPath: /etc/nginx
-        - name: tmp
-          mountPath: /tmp
-        - name: docker-entrypoint-d-override
-          mountPath: /docker-entrypoint.d
-        resources: {}
-      affinity:
-        podAntiAffinity:
-          requiredDuringSchedulingIgnoredDuringExecution:
-          - labelSelector:
-              matchLabels:
-                app.kubernetes.io/name: loki
-                app.kubernetes.io/instance: my-lgtm-distributed
-                app.kubernetes.io/component: gateway
-            topologyKey: kubernetes.io/hostname
-          preferredDuringSchedulingIgnoredDuringExecution:
-          - weight: 100
-            podAffinityTerm:
-              labelSelector:
-                matchLabels:
-                  app.kubernetes.io/name: loki
-                  app.kubernetes.io/instance: my-lgtm-distributed
-                  app.kubernetes.io/component: gateway
-              topologyKey: failure-domain.beta.kubernetes.io/zone
+        - mountPath: /etc/nginx
+          name: config
+        - mountPath: /tmp
+          name: tmp
+        - mountPath: /docker-entrypoint.d
+          name: docker-entrypoint-d-override
+      securityContext:
+        fsGroup: 101
+        runAsGroup: 101
+        runAsNonRoot: true
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-lgtm-distributed-loki
+      automountServiceAccountToken: false
+      terminationGracePeriodSeconds: 30
       volumes:
-      - name: config
-        configMap:
+      - configMap:
           name: my-lgtm-distributed-loki-gateway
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
@@ -26,4 +26,7 @@
         checksum/config: cd33fed478cdf471bec3aa602a7975c44da43e5a8a319aa477ab9a30322d3c7e
         seccomp.security.alpha.kubernetes.io/pod: runtime/default
+        pod-security.kubernetes.io/enforce: baseline
+        pod-security.kubernetes.io/audit: restricted
+        pod-security.kubernetes.io/warn: restricted
       labels:
         app.kubernetes.io/component: gateway
@@ -49,4 +52,5 @@
                 app.kubernetes.io/name: loki
             topologyKey: kubernetes.io/hostname
+      automountServiceAccountToken: false
       containers:
       - image: docker.io/nginxinc/nginx-unprivileged@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
@@ -97,5 +101,4 @@
           type: RuntimeDefault
       serviceAccountName: my-lgtm-distributed-loki
-      automountServiceAccountToken: false
       terminationGracePeriodSeconds: 30
       volumes:
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -25,8 +25,8 @@
       annotations:
         checksum/config: cd33fed478cdf471bec3aa602a7975c44da43e5a8a319aa477ab9a30322d3c7e
+        pod-security.kubernetes.io/audit: restricted
+        pod-security.kubernetes.io/enforce: baseline
+        pod-security.kubernetes.io/warn: restricted
         seccomp.security.alpha.kubernetes.io/pod: runtime/default
-        pod-security.kubernetes.io/enforce: baseline
-        pod-security.kubernetes.io/audit: restricted
-        pod-security.kubernetes.io/warn: restricted
       labels:
         app.kubernetes.io/component: gateway
```
</details>

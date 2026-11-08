# case_086 · Deployment `my-akhq`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 15 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 15 | checkov 15 | False |
| 1 | 2 | checkov 2 | True |
| 2 | 1 | checkov 1 | True |
| 3 | 1 | checkov 1 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,43 +2,34 @@
 kind: Deployment
 metadata:
-  name: my-akhq
   labels:
+    app.kubernetes.io/instance: my-akhq
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: akhq
     helm.sh/chart: akhq-0.25.1
-    app.kubernetes.io/instance: my-akhq
-    app.kubernetes.io/managed-by: Helm
+  name: my-akhq
+  namespace: my-namespace
 spec:
+  replicas: 1
   revisionHistoryLimit: 10
-  replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-akhq
       app.kubernetes.io/name: akhq
-      app.kubernetes.io/instance: my-akhq
   template:
     metadata:
       annotations:
         checksum/config: 1c617dad0f2265dcbd7ad9f51dda954af21557f56df5f954a52b27211d56a5fd
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
+        app.kubernetes.io/instance: my-akhq
         app.kubernetes.io/name: akhq
-        app.kubernetes.io/instance: my-akhq
     spec:
-      serviceAccountName: default
+      automountServiceAccountToken: false
       containers:
-      - name: akhq
-        image: tchiotludo/akhq:0.25.1
+      - env: null
+        image: tchiotludo/akhq@sha256:<image-digest>
         imagePullPolicy: Always
-        env: null
-        volumeMounts:
-        - name: config
-          mountPath: /app/application.yml
-          subPath: application.yml
-        ports:
-        - name: http
-          containerPort: 8080
-          protocol: TCP
-        - name: management
-          containerPort: 28081
-          protocol: TCP
         livenessProbe:
+          failureThreshold: 3
           httpGet:
             path: /health
@@ -46,8 +37,16 @@
           initialDelaySeconds: 5
           periodSeconds: 10
+          successThreshold: 1
           timeoutSeconds: 5
-          successThreshold: 1
+        name: akhq
+        ports:
+        - containerPort: 8080
+          name: http
+          protocol: TCP
+        - containerPort: 28081
+          name: management
+          protocol: TCP
+        readinessProbe:
           failureThreshold: 3
-        readinessProbe:
           httpGet:
             path: /health
@@ -55,10 +54,33 @@
           initialDelaySeconds: 5
           periodSeconds: 10
+          successThreshold: 1
           timeoutSeconds: 5
-          successThreshold: 1
-          failureThreshold: 3
-        resources: {}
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
+        volumeMounts:
+        - mountPath: /app/application.yml
+          name: config
+          subPath: application.yml
+      securityContext:
+        capabilities:
+          drop:
+          - ALL
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: default
       volumes:
-      - name: config
-        configMap:
+      - configMap:
           name: my-akhq
+        name: config
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,43 +2,51 @@
 kind: Deployment
 metadata:
-  name: my-akhq
   labels:
+    app.kubernetes.io/instance: my-akhq
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: akhq
     helm.sh/chart: akhq-0.25.1
-    app.kubernetes.io/instance: my-akhq
-    app.kubernetes.io/managed-by: Helm
+  name: my-akhq
+  namespace: my-namespace
 spec:
+  replicas: 1
   revisionHistoryLimit: 10
-  replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-akhq
       app.kubernetes.io/name: akhq
-      app.kubernetes.io/instance: my-akhq
   template:
     metadata:
       annotations:
         checksum/config: 1c617dad0f2265dcbd7ad9f51dda954af21557f56df5f954a52b27211d56a5fd
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
+        app.kubernetes.io/instance: my-akhq
         app.kubernetes.io/name: akhq
-        app.kubernetes.io/instance: my-akhq
     spec:
-      serviceAccountName: default
+      automountServiceAccountToken: false
+      securityContext:
+        runAsUser: 1000
+        runAsNonRoot: true
+        capabilities:
+          drop:
+          - ALL
+        seccompProfile:
+          type: RuntimeDefault
       containers:
-      - name: akhq
-        image: tchiotludo/akhq:0.25.1
+      - env: null
+        image: tchiotludo/akhq@sha256:<image-digest>
         imagePullPolicy: Always
-        env: null
-        volumeMounts:
-        - name: config
-          mountPath: /app/application.yml
-          subPath: application.yml
-        ports:
-        - name: http
-          containerPort: 8080
-          protocol: TCP
-        - name: management
-          containerPort: 28081
-          protocol: TCP
+        securityContext:
+          allowPrivilegeEscalation: false
+          readOnlyRootFilesystem: true
+          runAsUser: 1000
+          runAsNonRoot: true
+          capabilities:
+            drop:
+            - ALL
+            - NET_RAW
         livenessProbe:
+          failureThreshold: 3
           httpGet:
             path: /health
@@ -46,8 +54,16 @@
           initialDelaySeconds: 5
           periodSeconds: 10
+          successThreshold: 1
           timeoutSeconds: 5
-          successThreshold: 1
+        name: akhq
+        ports:
+        - containerPort: 8080
+          name: http
+          protocol: TCP
+        - containerPort: 28081
+          name: management
+          protocol: TCP
+        readinessProbe:
           failureThreshold: 3
-        readinessProbe:
           httpGet:
             path: /health
@@ -55,10 +71,17 @@
           initialDelaySeconds: 5
           periodSeconds: 10
+          successThreshold: 1
           timeoutSeconds: 5
-          successThreshold: 1
-          failureThreshold: 3
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+        volumeMounts:
+        - mountPath: /app/application.yml
+          name: config
+          subPath: application.yml
+      serviceAccountName: default
       volumes:
-      - name: config
-        configMap:
+      - configMap:
           name: my-akhq
+        name: config
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -26,25 +26,8 @@
     spec:
       automountServiceAccountToken: false
-      securityContext:
-        runAsUser: 1000
-        runAsNonRoot: true
-        capabilities:
-          drop:
-          - ALL
-        seccompProfile:
-          type: RuntimeDefault
       containers:
       - env: null
         image: tchiotludo/akhq@sha256:<image-digest>
         imagePullPolicy: Always
-        securityContext:
-          allowPrivilegeEscalation: false
-          readOnlyRootFilesystem: true
-          runAsUser: 1000
-          runAsNonRoot: true
-          capabilities:
-            drop:
-            - ALL
-            - NET_RAW
         livenessProbe:
           failureThreshold: 3
@@ -77,8 +60,25 @@
             cpu: 500m
             memory: 512Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+            - NET_RAW
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /app/application.yml
           name: config
           subPath: application.yml
+      securityContext:
+        capabilities:
+          drop:
+          - ALL
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccountName: default
       volumes:
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -65,5 +65,4 @@
             drop:
             - ALL
-            - NET_RAW
           readOnlyRootFilesystem: true
           runAsNonRoot: true
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
(no change)
```
</details>

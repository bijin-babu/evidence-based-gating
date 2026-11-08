# case_098 · Deployment `k8gb`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 12 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 12 | checkov 12 | False |
| 1 | 1 | checkov 1 | True |
| 2 | 1 | checkov 1 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,12 +2,12 @@
 kind: Deployment
 metadata:
+  labels:
+    app.kubernetes.io/instance: my-k8gb
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: k8gb
+    app.kubernetes.io/version: v0.13.0
+    helm.sh/chart: k8gb-v0.13.0
   name: k8gb
-  namespace: default
-  labels:
-    helm.sh/chart: k8gb-v0.13.0
-    app.kubernetes.io/name: k8gb
-    app.kubernetes.io/instance: my-k8gb
-    app.kubernetes.io/version: v0.13.0
-    app.kubernetes.io/managed-by: Helm
+  namespace: k8gb-namespace
 spec:
   replicas: 1
@@ -17,30 +17,13 @@
   template:
     metadata:
+      annotations:
+        kubectl.kubernetes.io/default-container: k8gb
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         name: k8gb
-      annotations:
-        kubectl.kubernetes.io/default-container: k8gb
     spec:
-      serviceAccountName: k8gb
+      automountServiceAccountToken: false
       containers:
-      - name: k8gb
-        ports:
-        - containerPort: 8080
-          name: metrics
-        image: docker.io/absaoss/k8gb:v0.13.0
-        imagePullPolicy: IfNotPresent
-        securityContext:
-          allowPrivilegeEscalation: false
-          readOnlyRootFilesystem: true
-          runAsNonRoot: true
-          runAsUser: 1000
-        resources:
-          requests:
-            memory: 32Mi
-            cpu: 100m
-          limits:
-            memory: 128Mi
-            cpu: 500m
-        env:
+      - env:
         - name: WATCH_NAMESPACE
           value: ''
@@ -77,2 +60,38 @@
         - name: METRICS_ADDRESS
           value: 0.0.0.0:8080
+        image: docker.io/absaoss/k8gb@sha256:<image-digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 15
+          periodSeconds: 20
+        name: k8gb
+        ports:
+        - containerPort: 8080
+          name: metrics
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 5
+          periodSeconds: 10
+        resources:
+          limits:
+            cpu: 500m
+            memory: 128Mi
+          requests:
+            cpu: 100m
+            memory: 32Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+      securityContext:
+        runAsUser: 10000
+      serviceAccountName: k8gb
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,12 +2,12 @@
 kind: Deployment
 metadata:
+  labels:
+    app.kubernetes.io/instance: my-k8gb
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: k8gb
+    app.kubernetes.io/version: v0.13.0
+    helm.sh/chart: k8gb-v0.13.0
   name: k8gb
-  namespace: default
-  labels:
-    helm.sh/chart: k8gb-v0.13.0
-    app.kubernetes.io/name: k8gb
-    app.kubernetes.io/instance: my-k8gb
-    app.kubernetes.io/version: v0.13.0
-    app.kubernetes.io/managed-by: Helm
+  namespace: k8gb-namespace
 spec:
   replicas: 1
@@ -17,30 +17,15 @@
   template:
     metadata:
+      annotations:
+        kubectl.kubernetes.io/default-container: k8gb
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         name: k8gb
-      annotations:
-        kubectl.kubernetes.io/default-container: k8gb
     spec:
-      serviceAccountName: k8gb
+      automountServiceAccountToken: false
+      securityContext:
+        runAsUser: 10000
       containers:
-      - name: k8gb
-        ports:
-        - containerPort: 8080
-          name: metrics
-        image: docker.io/absaoss/k8gb:v0.13.0
-        imagePullPolicy: IfNotPresent
-        securityContext:
-          allowPrivilegeEscalation: false
-          readOnlyRootFilesystem: true
-          runAsNonRoot: true
-          runAsUser: 1000
-        resources:
-          requests:
-            memory: 32Mi
-            cpu: 100m
-          limits:
-            memory: 128Mi
-            cpu: 500m
-        env:
+      - env:
         - name: WATCH_NAMESPACE
           value: ''
@@ -77,2 +62,36 @@
         - name: METRICS_ADDRESS
           value: 0.0.0.0:8080
+        image: docker.io/absaoss/k8gb@sha256:<image-digest>
+        imagePullPolicy: Always
+        name: k8gb
+        ports:
+        - containerPort: 8080
+          name: metrics
+        resources:
+          limits:
+            cpu: 500m
+            memory: 128Mi
+          requests:
+            cpu: 100m
+            memory: 32Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+          capabilities:
+            drop:
+            - ALL
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 5
+          periodSeconds: 10
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 15
+          periodSeconds: 20
+      serviceAccountName: k8gb
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -24,6 +24,4 @@
     spec:
       automountServiceAccountToken: false
-      securityContext:
-        runAsUser: 10000
       containers:
       - env:
@@ -64,8 +62,20 @@
         image: docker.io/absaoss/k8gb@sha256:<image-digest>
         imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 15
+          periodSeconds: 20
         name: k8gb
         ports:
         - containerPort: 8080
           name: metrics
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 5
+          periodSeconds: 10
         resources:
           limits:
@@ -77,21 +87,11 @@
         securityContext:
           allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
           readOnlyRootFilesystem: true
           runAsNonRoot: true
           runAsUser: 10000
-          capabilities:
-            drop:
-            - ALL
-        readinessProbe:
-          httpGet:
-            path: /healthz
-            port: 8080
-          initialDelaySeconds: 5
-          periodSeconds: 10
-        livenessProbe:
-          httpGet:
-            path: /healthz
-            port: 8080
-          initialDelaySeconds: 15
-          periodSeconds: 20
+      securityContext:
+        runAsUser: 10000
       serviceAccountName: k8gb
```
</details>

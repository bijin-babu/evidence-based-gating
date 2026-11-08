# case_098 · Deployment `k8gb`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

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
+  namespace: my-namespace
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
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 10
+          periodSeconds: 5
+        readinessProbe:
+          httpGet:
+            path: /ready
+            port: 8080
+          initialDelaySeconds: 10
+          periodSeconds: 5
+      serviceAccountName: k8gb
```

# case_045 · Deployment `my-ollama`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.cpu` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.memory` | security setting |
| `$.spec.template.spec.containers[0].resources.requests.cpu` | security setting |
| `$.spec.template.spec.containers[0].resources.requests.memory` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,46 +2,34 @@
 kind: Deployment
 metadata:
+  labels:
+    app.kubernetes.io/instance: my-ollama
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: ollama
+    app.kubernetes.io/version: 0.3.10
+    helm.sh/chart: ollama-0.58.0
   name: my-ollama
-  labels:
-    helm.sh/chart: ollama-0.58.0
-    app.kubernetes.io/name: ollama
-    app.kubernetes.io/instance: my-ollama
-    app.kubernetes.io/version: 0.3.10
-    app.kubernetes.io/managed-by: Helm
+  namespace: custom-namespace
 spec:
   replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-ollama
       app.kubernetes.io/name: ollama
-      app.kubernetes.io/instance: my-ollama
   template:
     metadata:
       labels:
+        app.kubernetes.io/instance: my-ollama
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: ollama
+        app.kubernetes.io/version: 0.3.10
         helm.sh/chart: ollama-0.58.0
-        app.kubernetes.io/name: ollama
-        app.kubernetes.io/instance: my-ollama
-        app.kubernetes.io/version: 0.3.10
-        app.kubernetes.io/managed-by: Helm
     spec:
-      serviceAccountName: my-ollama
-      securityContext: {}
       containers:
-      - name: ollama
-        securityContext: {}
-        image: ollama/ollama:0.3.10
-        imagePullPolicy: IfNotPresent
-        ports:
-        - name: http
-          containerPort: 11434
-          protocol: TCP
+      - args: null
         env: null
-        args: null
-        resources:
-          limits: {}
-          requests: {}
-        volumeMounts:
-        - name: ollama-data
-          mountPath: /root/.ollama
+        image: ollama/ollama@sha256:<image-digest>
+        imagePullPolicy: Always
         livenessProbe:
+          failureThreshold: 6
           httpGet:
             path: /
@@ -49,8 +37,13 @@
           initialDelaySeconds: 60
           periodSeconds: 10
+          successThreshold: 1
           timeoutSeconds: 5
-          successThreshold: 1
+        name: ollama
+        ports:
+        - containerPort: 11434
+          name: http
+          protocol: TCP
+        readinessProbe:
           failureThreshold: 6
-        readinessProbe:
           httpGet:
             path: /
@@ -58,8 +51,32 @@
           initialDelaySeconds: 30
           periodSeconds: 5
+          successThreshold: 1
           timeoutSeconds: 3
-          successThreshold: 1
-          failureThreshold: 6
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
+        volumeMounts:
+        - mountPath: /root/.ollama
+          name: ollama-data
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-ollama
+      automountServiceAccountToken: false
       volumes:
-      - name: ollama-data
-        emptyDir: {}
+      - emptyDir: {}
+        name: ollama-data
```

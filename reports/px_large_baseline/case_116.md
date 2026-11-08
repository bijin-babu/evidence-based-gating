# case_116 · Deployment `my-metabase`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,29 +2,33 @@
 kind: Deployment
 metadata:
-  name: my-metabase
-  namespace: default
   labels:
     app: metabase
     chart: metabase-2.16.7
+    heritage: Helm
     release: my-metabase
-    heritage: Helm
+  name: my-metabase
+  namespace: custom-namespace
 spec:
+  replicas: 1
   selector:
     matchLabels:
       app: metabase
-  replicas: 1
   template:
     metadata:
       annotations:
         checksum/config: 50b9ccbc5093b62d73a531fd7f071a37fb516db5e9caa609fa7cf0e688092cab
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app: metabase
         release: my-metabase
     spec:
+      automountServiceAccountToken: false
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 1000
+        seccompProfile:
+          type: RuntimeDefault
       containers:
-      - name: metabase
-        image: metabase/metabase:v0.50.6
-        imagePullPolicy: IfNotPresent
-        env:
+      - env:
         - name: MB_JETTY_HOST
           value: 0.0.0.0
@@ -43,7 +47,8 @@
         - name: MB_COLORIZE_LOGS
           value: 'true'
-        ports:
-        - containerPort: 3000
+        image: metabase/metabase@sha256:<digest>
+        imagePullPolicy: Always
         livenessProbe:
+          failureThreshold: 6
           httpGet:
             path: /api/health
@@ -51,5 +56,7 @@
           initialDelaySeconds: 120
           timeoutSeconds: 30
-          failureThreshold: 6
+        name: metabase
+        ports:
+        - containerPort: 3000
         readinessProbe:
           httpGet:
@@ -57,8 +64,18 @@
             port: 3000
           initialDelaySeconds: 30
+          periodSeconds: 5
           timeoutSeconds: 3
-          periodSeconds: 5
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 1Gi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
       serviceAccountName: default
-      automountServiceAccountToken: true
       volumes: null
```

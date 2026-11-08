# case_147 · Deployment `my-rbac-manager`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,10 +2,11 @@
 kind: Deployment
 metadata:
-  name: my-rbac-manager
   labels:
     app: rbac-manager
     chart: rbac-manager-1.21.0
+    heritage: Helm
     release: my-rbac-manager
-    heritage: Helm
+  name: my-rbac-manager
+  namespace: rbac-manager
 spec:
   replicas: 1
@@ -19,27 +20,41 @@
         app: rbac-manager
         release: my-rbac-manager
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
-      serviceAccountName: my-rbac-manager
-      securityContext: {}
+      automountServiceAccountToken: false
+      securityContext:
+        runAsUser: 10000
       containers:
-      - name: rbac-manager
-        image: quay.io/reactiveops/rbac-manager:v1.9.0
+      - command:
+        - /rbac-manager
+        image: quay.io/reactiveops/rbac-manager@sha256:<IMAGE_DIGEST>
         imagePullPolicy: Always
-        command:
-        - /rbac-manager
-        readinessProbe:
+        livenessProbe:
           httpGet:
-            scheme: HTTP
             path: /metrics
             port: 8042
-          initialDelaySeconds: 5
-          timeoutSeconds: 3
-          periodSeconds: 3
+            scheme: HTTP
+        name: rbac-manager
+        ports:
+        - containerPort: 8042
+          name: http-metrics
+          protocol: TCP
+        readinessProbe:
           failureThreshold: 3
-        livenessProbe:
           httpGet:
-            scheme: HTTP
             path: /metrics
             port: 8042
+            scheme: HTTP
+          initialDelaySeconds: 5
+          periodSeconds: 3
+          timeoutSeconds: 3
+        resources:
+          limits:
+            cpu: 100m
+            memory: 128Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -50,13 +65,3 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-        ports:
-        - name: http-metrics
-          containerPort: 8042
-          protocol: TCP
-        resources:
-          limits:
-            cpu: 100m
-            memory: 128Mi
-          requests:
-            cpu: 100m
-            memory: 128Mi
+      serviceAccountName: my-rbac-manager
```

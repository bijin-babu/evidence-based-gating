# case_082 · Deployment `my-kwatch`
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
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,30 +2,43 @@
 kind: Deployment
 metadata:
+  labels:
+    app.kubernetes.io/instance: my-kwatch
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: kwatch
+    app.kubernetes.io/version: v0.10.0
+    helm.sh/chart: kwatch-0.10.0
   name: my-kwatch
-  namespace: default
-  labels:
-    helm.sh/chart: kwatch-0.10.0
-    app.kubernetes.io/name: kwatch
-    app.kubernetes.io/instance: my-kwatch
-    app.kubernetes.io/version: v0.10.0
-    app.kubernetes.io/managed-by: Helm
+  namespace: kwatch-namespace
 spec:
   replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-kwatch
       app.kubernetes.io/name: kwatch
-      app.kubernetes.io/instance: my-kwatch
   template:
     metadata:
       annotations:
         checksum/config: f9b295a6f8b143e56c38e4b80e290f32cff26c2e0fde9abf71c90505cde664da
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
+        app.kubernetes.io/instance: my-kwatch
         app.kubernetes.io/name: kwatch
-        app.kubernetes.io/instance: my-kwatch
     spec:
-      restartPolicy: Always
-      serviceAccountName: my-kwatch
+      automountServiceAccountToken: false
+      securityContext:
+        runAsUser: 10001
+        runAsGroup: 1001
+        runAsNonRoot: true
       containers:
-      - name: kwatch
+      - env:
+        - name: CONFIG_FILE
+          value: /config/config.yaml
+        image: ghcr.io/abahmed/kwatch@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        name: kwatch
+        resources:
+          limits:
+            cpu: 100m
+            memory: 128Mi
         securityContext:
           readOnlyRootFilesystem: true
@@ -33,18 +46,27 @@
           runAsNonRoot: true
           runAsUser: 101
-        image: ghcr.io/abahmed/kwatch:v0.10.0
-        imagePullPolicy: Always
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
         volumeMounts:
-        - name: config-volume
-          mountPath: /config
-        env:
-        - name: CONFIG_FILE
-          value: /config/config.yaml
-        resources:
-          limits:
-            cpu: 100m
-            memory: 128Mi
+        - mountPath: /config
+          name: config-volume
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 3
+          periodSeconds: 3
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 3
+          periodSeconds: 3
+      restartPolicy: Always
+      serviceAccountName: my-kwatch
       volumes:
-      - name: config-volume
-        configMap:
+      - configMap:
           name: my-kwatch
+        name: config-volume
```

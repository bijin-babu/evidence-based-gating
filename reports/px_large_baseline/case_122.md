# case_122 · Deployment `my-telegraf`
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
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,38 +2,69 @@
 kind: Deployment
 metadata:
-  name: my-telegraf
   labels:
-    helm.sh/chart: telegraf-1.8.53
+    app.kubernetes.io/instance: my-telegraf
     app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: telegraf
-    app.kubernetes.io/instance: my-telegraf
+    helm.sh/chart: telegraf-1.8.53
+  name: my-telegraf
+  namespace: monitoring
 spec:
   replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-telegraf
       app.kubernetes.io/name: telegraf
-      app.kubernetes.io/instance: my-telegraf
   template:
     metadata:
-      labels:
-        app.kubernetes.io/name: telegraf
-        app.kubernetes.io/instance: my-telegraf
       annotations:
         checksum/config: 735e86ba5e2a2d25ef826dddd0c5f15eb51c7f3b0b8f7f88e33d03f6501964ba
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
+      labels:
+        app.kubernetes.io/instance: my-telegraf
+        app.kubernetes.io/name: telegraf
     spec:
-      serviceAccountName: my-telegraf
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 1000
+        seccompProfile:
+          type: RuntimeDefault
       containers:
-      - name: telegraf
-        image: docker.io/library/telegraf:1.31-alpine
-        imagePullPolicy: IfNotPresent
-        resources: {}
-        env:
+      - env:
         - name: HOSTNAME
           value: telegraf-polling-service
+        image: docker.io/library/telegraf@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+        imagePullPolicy: Always
+        name: telegraf
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
         volumeMounts:
-        - name: config
-          mountPath: /etc/telegraf
+        - mountPath: /etc/telegraf
+          name: config
+        livenessProbe:
+          httpGet:
+            path: /health
+            port: 8080
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        readinessProbe:
+          httpGet:
+            path: /health
+            port: 8080
+          initialDelaySeconds: 30
+          periodSeconds: 10
+      serviceAccountName: my-telegraf
+      automountServiceAccountToken: false
       volumes:
-      - name: config
-        configMap:
+      - configMap:
           name: my-telegraf
+        name: config
```

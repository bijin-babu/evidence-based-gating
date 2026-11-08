# case_120 · Pod `my-prometheus-mongodb-exporter-test-connection`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.containers[0].image |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.automountServiceAccountToken` | security setting |
| `$.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.containers[0].livenessProbe` | security setting |
| `$.spec.containers[0].readinessProbe` | security setting |
| `$.spec.containers[0].resources` | security setting |
| `$.spec.containers[0].securityContext` | security setting |
| `$.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,21 +2,52 @@
 kind: Pod
 metadata:
-  name: my-prometheus-mongodb-exporter-test-connection
-  labels:
-    helm.sh/chart: prometheus-mongodb-exporter-3.6.0
-    app.kubernetes.io/name: prometheus-mongodb-exporter
-    app.kubernetes.io/instance: my-prometheus-mongodb-exporter
-    app.kubernetes.io/version: 0.40.0
-    app.kubernetes.io/managed-by: Helm
   annotations:
     helm.sh/hook: test-success
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
+  labels:
+    app.kubernetes.io/instance: my-prometheus-mongodb-exporter
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: prometheus-mongodb-exporter
+    app.kubernetes.io/version: 0.40.0
+    helm.sh/chart: prometheus-mongodb-exporter-3.6.0
+  name: my-prometheus-mongodb-exporter-test-connection
+  namespace: custom-namespace
 spec:
   containers:
-  - name: wget
-    image: busybox
+  - args:
+    - -qO-
+    - my-prometheus-mongodb-exporter:9216/metrics
     command:
     - wget
-    args:
-    - -qO-
-    - my-prometheus-mongodb-exporter:9216/metrics
+    image: busybox@sha256:e9fa5e1c3c6d7c385d37699209a2d54fd87244601d2487e893b4b0efa8b0467b
+    name: wget
+    resources:
+      requests:
+        cpu: 100m
+        memory: 128Mi
+      limits:
+        cpu: 200m
+        memory: 256Mi
+    securityContext:
+      allowPrivilegeEscalation: false
+      readOnlyRootFilesystem: true
+      capabilities:
+        drop:
+        - ALL
+      runAsNonRoot: true
+      runAsUser: 1000
+    livenessProbe:
+      tcpSocket:
+        port: 9216
+      initialDelaySeconds: 5
+      periodSeconds: 10
+    readinessProbe:
+      tcpSocket:
+        port: 9216
+      initialDelaySeconds: 5
+      periodSeconds: 10
+  securityContext:
+    runAsUser: 1000
+    runAsNonRoot: true
+  automountServiceAccountToken: false
   restartPolicy: Never
```

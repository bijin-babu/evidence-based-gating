# case_058 · Pod `my-uptime-kuma-test-connection`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.containers[0].image |

## What changed

| Path | Type |
|---|---|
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
@@ -2,20 +2,51 @@
 kind: Pod
 metadata:
-  name: my-uptime-kuma-test-connection
-  labels:
-    helm.sh/chart: uptime-kuma-2.19.4
-    app.kubernetes.io/name: uptime-kuma
-    app.kubernetes.io/instance: my-uptime-kuma
-    app.kubernetes.io/version: 1.23.13
-    app.kubernetes.io/managed-by: Helm
   annotations:
     helm.sh/hook: test
+  labels:
+    app.kubernetes.io/instance: my-uptime-kuma
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: uptime-kuma
+    app.kubernetes.io/version: 1.23.13
+    helm.sh/chart: uptime-kuma-2.19.4
+  name: my-uptime-kuma-test-connection
+  namespace: custom-namespace
 spec:
   containers:
-  - name: wget
-    image: busybox
+  - args:
+    - my-uptime-kuma:3001
     command:
     - wget
-    args:
-    - my-uptime-kuma:3001
+    image: busybox@sha256:abcdef1234567890
+    name: wget
+    securityContext:
+      allowPrivilegeEscalation: false
+      capabilities:
+        drop:
+        - ALL
+      readOnlyRootFilesystem: true
+      runAsNonRoot: true
+      runAsUser: 10001
+    resources:
+      requests:
+        memory: 64Mi
+        cpu: 250m
+      limits:
+        memory: 128Mi
+        cpu: 500m
+    livenessProbe:
+      tcpSocket:
+        port: 80
+      initialDelaySeconds: 5
+      periodSeconds: 10
+    readinessProbe:
+      tcpSocket:
+        port: 80
+      initialDelaySeconds: 5
+      periodSeconds: 10
+  automountServiceAccountToken: false
   restartPolicy: Never
+  securityContext:
+    seccompProfile:
+      type: RuntimeDefault
+    runAsUser: 10001
```

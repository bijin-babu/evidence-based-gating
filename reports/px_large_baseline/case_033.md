# case_033 · Pod `my-kubeview-test-connection`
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
@@ -2,20 +2,52 @@
 kind: Pod
 metadata:
-  name: my-kubeview-test-connection
-  labels:
-    app.kubernetes.io/name: kubeview
-    helm.sh/chart: kubeview-0.1.31
-    app.kubernetes.io/instance: my-kubeview
-    app.kubernetes.io/version: 0.1.31
-    app.kubernetes.io/managed-by: Helm
   annotations:
     helm.sh/hook: test-success
+  labels:
+    app.kubernetes.io/instance: my-kubeview
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: kubeview
+    app.kubernetes.io/version: 0.1.31
+    helm.sh/chart: kubeview-0.1.31
+  name: my-kubeview-test-connection
+  namespace: my-namespace
 spec:
   containers:
-  - name: wget
-    image: busybox
+  - args:
+    - my-kubeview:80
     command:
     - wget
-    args:
-    - my-kubeview:80
+    image: busybox@sha256:e947c9a3fcc198f42551d4e5645a7a33e8e60ea8d8d08d6f7b776c7f758fe930
+    name: wget
+    securityContext:
+      allowPrivilegeEscalation: false
+      capabilities:
+        drop:
+        - ALL
+      readOnlyRootFilesystem: true
+      runAsNonRoot: true
+      runAsUser: 1000
+    resources:
+      requests:
+        memory: 64Mi
+        cpu: 250m
+      limits:
+        memory: 128Mi
+        cpu: 500m
+    livenessProbe:
+      httpGet:
+        path: /
+        port: 80
+      initialDelaySeconds: 5
+      periodSeconds: 10
+    readinessProbe:
+      httpGet:
+        path: /
+        port: 80
+      initialDelaySeconds: 5
+      periodSeconds: 10
+  securityContext:
+    runAsUser: 1000
+    runAsNonRoot: true
+  automountServiceAccountToken: false
   restartPolicy: Never
```

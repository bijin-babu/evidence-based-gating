# case_050 · Pod `my-autocert-test-connection`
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
@@ -2,19 +2,53 @@
 kind: Pod
 metadata:
-  name: my-autocert-test-connection
+  annotations:
+    helm.sh/hook: test-success
   labels:
+    app.kubernetes.io/instance: my-autocert
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: autocert
     helm.sh/chart: autocert-1.19.3
-    app.kubernetes.io/instance: my-autocert
-    app.kubernetes.io/managed-by: Helm
-  annotations:
-    helm.sh/hook: test-success
+  name: my-autocert-test-connection
+  namespace: my-namespace
 spec:
   containers:
-  - name: wget
-    image: busybox
+  - args:
+    - my-autocert:443
     command:
     - wget
-    args:
-    - my-autocert:443
+    image: busybox@sha256:<digest>
+    name: wget
+    securityContext:
+      allowPrivilegeEscalation: false
+      runAsNonRoot: true
+      runAsUser: 1000
+      readOnlyRootFilesystem: true
+      capabilities:
+        drop:
+        - ALL
+    resources:
+      requests:
+        cpu: 100m
+        memory: 128Mi
+      limits:
+        cpu: 200m
+        memory: 256Mi
+    livenessProbe:
+      httpGet:
+        path: /healthz
+        port: 8080
+      initialDelaySeconds: 3
+      periodSeconds: 3
+    readinessProbe:
+      httpGet:
+        path: /ready
+        port: 8080
+      initialDelaySeconds: 3
+      periodSeconds: 3
   restartPolicy: Never
+  securityContext:
+    runAsUser: 1000
+    runAsNonRoot: true
+    seccompProfile:
+      type: RuntimeDefault
+  automountServiceAccountToken: false
```

# case_027 · Pod `my-autocert-step-certificates-test-connection`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.containers[0].image |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – review** |
| `$.spec.automountServiceAccountToken` | security setting |
| `$.spec.containers[0].image` | ⚠️ **not a security setting – review** |
| `$.spec.containers[0].livenessProbe` | security setting |
| `$.spec.containers[0].readinessProbe` | security setting |
| `$.spec.containers[0].resources` | security setting |
| `$.spec.containers[0].securityContext` | security setting |
| `$.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,23 +2,54 @@
 kind: Pod
 metadata:
-  name: my-autocert-step-certificates-test-connection
-  namespace: default
-  labels:
-    helm.sh/chart: step-certificates-1.25.0
-    app.kubernetes.io/name: step-certificates
-    app.kubernetes.io/instance: my-autocert
-    app.kubernetes.io/version: 0.25.0
-    app.kubernetes.io/managed-by: Helm
   annotations:
     helm.sh/hook: test
+  labels:
+    app.kubernetes.io/instance: my-autocert
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: step-certificates
+    app.kubernetes.io/version: 0.25.0
+    helm.sh/chart: step-certificates-1.25.0
+  name: my-autocert-step-certificates-test-connection
+  namespace: custom-namespace
 spec:
   containers:
-  - name: curl
-    image: alpine/curl
-    command:
-    - curl
-    args:
+  - args:
     - -s
     - -k
     - https://my-autocert-step-certificates:443/health
+    command:
+    - curl
+    image: alpine/curl:latest
+    name: curl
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
+        cpu: 100m
+      limits:
+        memory: 128Mi
+        cpu: 200m
+    livenessProbe:
+      httpGet:
+        path: /health
+        port: 443
+      initialDelaySeconds: 5
+      periodSeconds: 10
+    readinessProbe:
+      httpGet:
+        path: /health
+        port: 443
+      initialDelaySeconds: 5
+      periodSeconds: 10
   restartPolicy: Never
+  securityContext:
+    runAsUser: 1000
+    runAsNonRoot: true
+  automountServiceAccountToken: false
```

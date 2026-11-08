# case_081 · Pod `my-k8tz-health-test`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.containers[0].image |

## What changed

| Path | Type |
|---|---|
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
@@ -2,20 +2,55 @@
 kind: Pod
 metadata:
+  annotations:
+    helm.sh/hook: test
+  labels:
+    app.kubernetes.io/instance: my-k8tz
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: k8tz
+    app.kubernetes.io/version: 0.16.2
+    helm.sh/chart: k8tz-0.16.2
   name: my-k8tz-health-test
   namespace: k8tz
-  labels:
-    helm.sh/chart: k8tz-0.16.2
-    app.kubernetes.io/name: k8tz
-    app.kubernetes.io/instance: my-k8tz
-    app.kubernetes.io/version: 0.16.2
-    app.kubernetes.io/managed-by: Helm
-  annotations:
-    helm.sh/hook: test
 spec:
   containers:
-  - name: curl
-    image: curlimages/curl:7.78.0
-    args:
+  - args:
     - --insecure
     - https://my-k8tz:443/health
+    image: curlimages/curl@sha256:e3c5d5e54623b85384b6d002f2b54675001b99651f11b8e17b89d465515e7d4a
+    name: curl
+    securityContext:
+      allowPrivilegeEscalation: false
+      capabilities:
+        drop:
+        - ALL
+      runAsNonRoot: true
+      runAsUser: 1000
+      readOnlyRootFilesystem: true
+    livenessProbe:
+      httpGet:
+        path: /health
+        port: 443
+        scheme: HTTPS
+      initialDelaySeconds: 5
+      periodSeconds: 10
+    readinessProbe:
+      httpGet:
+        path: /health
+        port: 443
+        scheme: HTTPS
+      initialDelaySeconds: 5
+      periodSeconds: 10
+    resources:
+      requests:
+        cpu: 100m
+        memory: 128Mi
+      limits:
+        cpu: 200m
+        memory: 256Mi
   restartPolicy: Never
+  securityContext:
+    runAsUser: 1000
+    runAsNonRoot: true
+    seccompProfile:
+      type: RuntimeDefault
+  automountServiceAccountToken: false
```

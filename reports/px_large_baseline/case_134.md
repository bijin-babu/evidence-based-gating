# case_134 · Pod `my-step-certificates-test-connection`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.containers[0].image |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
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
@@ -2,23 +2,56 @@
 kind: Pod
 metadata:
-  name: my-step-certificates-test-connection
-  namespace: default
-  labels:
-    helm.sh/chart: step-certificates-1.26.2
-    app.kubernetes.io/name: step-certificates
-    app.kubernetes.io/instance: my-step-certificates
-    app.kubernetes.io/version: 0.26.2
-    app.kubernetes.io/managed-by: Helm
   annotations:
     helm.sh/hook: test
+  labels:
+    app.kubernetes.io/instance: my-step-certificates
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: step-certificates
+    app.kubernetes.io/version: 0.26.2
+    helm.sh/chart: step-certificates-1.26.2
+  name: my-step-certificates-test-connection
+  namespace: certificates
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
     - https://my-step-certificates:443/health
+    command:
+    - curl
+    image: alpine/curl@sha256:<IMAGE_DIGEST>
+    name: curl
+    securityContext:
+      capabilities:
+        drop:
+        - ALL
+      allowPrivilegeEscalation: false
+      readOnlyRootFilesystem: true
+      runAsNonRoot: true
+      runAsUser: 1000
+    resources:
+      requests:
+        cpu: 100m
+        memory: 128Mi
+      limits:
+        cpu: 200m
+        memory: 256Mi
+    livenessProbe:
+      httpGet:
+        path: /health
+        port: 80
+      initialDelaySeconds: 5
+      periodSeconds: 10
+    readinessProbe:
+      httpGet:
+        path: /health
+        port: 80
+      initialDelaySeconds: 5
+      periodSeconds: 10
   restartPolicy: Never
+  securityContext:
+    runAsUser: 1000
+    runAsNonRoot: true
+    seccompProfile:
+      type: RuntimeDefault
+  automountServiceAccountToken: false
```

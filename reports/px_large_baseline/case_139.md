# case_139 · Pod `my-signoz-query-service-test-connection`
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
| `$.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.containers[0].livenessProbe` | security setting |
| `$.spec.containers[0].readinessProbe` | security setting |
| `$.spec.containers[0].resources` | security setting |
| `$.spec.containers[0].securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,21 +2,52 @@
 kind: Pod
 metadata:
-  name: my-signoz-query-service-test-connection
-  labels:
-    helm.sh/chart: signoz-0.52.0
-    app.kubernetes.io/name: signoz
-    app.kubernetes.io/instance: my-signoz
-    app.kubernetes.io/component: query-service
-    app.kubernetes.io/version: 0.54.0
-    app.kubernetes.io/managed-by: Helm
   annotations:
     helm.sh/hook: test-success
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
+  labels:
+    app.kubernetes.io/component: query-service
+    app.kubernetes.io/instance: my-signoz
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: signoz
+    app.kubernetes.io/version: 0.54.0
+    helm.sh/chart: signoz-0.52.0
+  name: my-signoz-query-service-test-connection
+  namespace: custom-namespace
 spec:
   containers:
-  - name: wget
-    image: docker.io/busybox:1.35
+  - args:
+    - http://my-signoz-query-service:8080/api/v1/health?live=1
     command:
     - wget
-    args:
-    - http://my-signoz-query-service:8080/api/v1/health?live=1
+    image: docker.io/busybox@sha256:e98811c0e493f35f685b3e4917719744d57e796b5b1c8e0b13561ecc98d1b433
+    imagePullPolicy: Always
+    name: wget
+    livenessProbe:
+      httpGet:
+        path: /healthz
+        port: 8080
+      initialDelaySeconds: 5
+      periodSeconds: 10
+    readinessProbe:
+      httpGet:
+        path: /healthz
+        port: 8080
+      initialDelaySeconds: 5
+      periodSeconds: 10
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
+  automountServiceAccountToken: false
   restartPolicy: Never
```

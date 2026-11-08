# case_135 · Deployment `my-gateway`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,14 +2,15 @@
 kind: Deployment
 metadata:
-  name: my-gateway
-  namespace: default
+  annotations:
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
   labels:
-    helm.sh/chart: gateway-1.23.1
     app: my-gateway
-    istio: my-gateway
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: my-gateway
     app.kubernetes.io/version: 1.23.1
-    app.kubernetes.io/managed-by: Helm
-  annotations: {}
+    helm.sh/chart: gateway-1.23.1
+    istio: my-gateway
+  name: my-gateway
+  namespace: my-namespace
 spec:
   selector:
@@ -26,33 +27,18 @@
         sidecar.istio.io/inject: 'true'
       labels:
-        sidecar.istio.io/inject: 'true'
         app: my-gateway
-        istio: my-gateway
         app.kubernetes.io/name: my-gateway
         app.kubernetes.io/version: 1.23.1
+        istio: my-gateway
+        sidecar.istio.io/inject: 'true'
     spec:
-      serviceAccountName: my-gateway
-      securityContext:
-        sysctls:
-        - name: net.ipv4.ip_unprivileged_port_start
-          value: '0'
       containers:
-      - name: istio-proxy
-        image: auto
-        securityContext:
-          capabilities:
-            drop:
-            - ALL
-          allowPrivilegeEscalation: false
-          privileged: false
-          readOnlyRootFilesystem: true
-          runAsUser: 1337
-          runAsGroup: 1337
-          runAsNonRoot: true
-        env: null
+      - env: null
+        image: auto:latest@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+        name: istio-proxy
         ports:
         - containerPort: 15090
+          name: http-envoy-prom
           protocol: TCP
-          name: http-envoy-prom
         resources:
           limits:
@@ -62,3 +48,32 @@
             cpu: 100m
             memory: 128Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          privileged: false
+          readOnlyRootFilesystem: true
+          runAsGroup: 1337
+          runAsNonRoot: true
+          runAsUser: 10000
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 15090
+          initialDelaySeconds: 3
+          periodSeconds: 3
+        readinessProbe:
+          httpGet:
+            path: /ready
+            port: 15090
+          initialDelaySeconds: 3
+          periodSeconds: 3
+      securityContext:
+        sysctls:
+        - name: net.ipv4.ip_unprivileged_port_start
+          value: '0'
+        runAsUser: 10000
+      automountServiceAccountToken: false
+      serviceAccountName: my-gateway
       terminationGracePeriodSeconds: 30
```

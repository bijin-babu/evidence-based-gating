# case_026 · Ingress `my-okteto-cluster-endpoint`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,30 +2,31 @@
 kind: Ingress
 metadata:
-  name: my-okteto-cluster-endpoint
+  annotations:
+    nginx.ingress.kubernetes.io/backend-protocol: HTTPS
+    nginx.ingress.kubernetes.io/proxy-ssl-server-name: 'on'
   labels:
-    app.kubernetes.io/name: my-okteto-cluster-endpoint
-    helm.sh/chart: okteto-1.24.2
+    app.kubernetes.io/component: cluster-endpoint
     app.kubernetes.io/instance: my-okteto
     app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: my-okteto-cluster-endpoint
     app.kubernetes.io/part-of: okteto
-    app.kubernetes.io/component: cluster-endpoint
-  annotations:
-    nginx.ingress.kubernetes.io/proxy-ssl-server-name: 'on'
-    nginx.ingress.kubernetes.io/backend-protocol: HTTPS
+    helm.sh/chart: okteto-1.24.2
+  name: my-okteto-cluster-endpoint
+  namespace: my-namespace
 spec:
   ingressClassName: okteto-controlplane-nginx
+  rules:
+  - host: kubernetes.localtest.me
+    http:
+      paths:
+      - backend:
+          service:
+            name: my-okteto-cluster-endpoint
+            port:
+              number: 443
+        path: /
+        pathType: Prefix
   tls:
   - hosts:
     - kubernetes.localtest.me
     secretName: default-ssl-certificate-selfsigned
-  rules:
-  - host: kubernetes.localtest.me
-    http:
-      paths:
-      - path: /
-        pathType: Prefix
-        backend:
-          service:
-            name: my-okteto-cluster-endpoint
-            port:
-              number: 443
```

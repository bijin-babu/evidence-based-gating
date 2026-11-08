# case_090 · Ingress `my-apim3-api-portal`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations.nginx.ingress.kubernetes.io/configuration-snippet` | security setting |
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,21 +2,15 @@
 kind: Ingress
 metadata:
-  name: my-apim3-api-portal
-  labels:
-    app.kubernetes.io/name: apim3
-    app.kubernetes.io/instance: my-apim3
-    app.kubernetes.io/version: 4.4.9
-    app.kubernetes.io/component: api
-    app.kubernetes.io/managed-by: Helm
-    helm.sh/chart: apim3-4.4.9
   annotations:
     kubernetes.io/ingress.class: nginx
-    nginx.ingress.kubernetes.io/configuration-snippet: 'etag on;
-
-      proxy_pass_header ETag;
-
-      proxy_set_header if-match "";
-
-      '
+  labels:
+    app.kubernetes.io/component: api
+    app.kubernetes.io/instance: my-apim3
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: apim3
+    app.kubernetes.io/version: 4.4.9
+    helm.sh/chart: apim3-4.4.9
+  name: my-apim3-api-portal
+  namespace: my-namespace
 spec:
   rules:
@@ -24,9 +18,9 @@
     http:
       paths:
-      - pathType: Prefix
-        path: /portal
-        backend:
+      - backend:
           service:
             name: my-apim3-api
             port:
               number: 83
+        path: /portal
+        pathType: Prefix
```

# case_043 · Ingress `my-harbor-ingress`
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
@@ -2,15 +2,4 @@
 kind: Ingress
 metadata:
-  name: my-harbor-ingress
-  labels:
-    heritage: Helm
-    release: my-harbor
-    chart: harbor
-    app: harbor
-    app.kubernetes.io/instance: my-harbor
-    app.kubernetes.io/name: harbor
-    app.kubernetes.io/managed-by: Helm
-    app.kubernetes.io/part-of: harbor
-    app.kubernetes.io/version: 2.11.1
   annotations:
     ingress.kubernetes.io/proxy-body-size: '0'
@@ -18,53 +7,65 @@
     nginx.ingress.kubernetes.io/proxy-body-size: '0'
     nginx.ingress.kubernetes.io/ssl-redirect: 'true'
+  labels:
+    app: harbor
+    app.kubernetes.io/instance: my-harbor
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: harbor
+    app.kubernetes.io/part-of: harbor
+    app.kubernetes.io/version: 2.11.1
+    chart: harbor
+    heritage: Helm
+    release: my-harbor
+  name: my-harbor-ingress
+  namespace: my-namespace
 spec:
-  tls:
-  - secretName: my-harbor-ingress
-    hosts:
-    - core.harbor.domain
   rules:
-  - http:
+  - host: core.harbor.domain
+    http:
       paths:
-      - path: /api/
-        pathType: Prefix
-        backend:
+      - backend:
           service:
             name: my-harbor-core
             port:
               number: 80
-      - path: /service/
+        path: /api/
         pathType: Prefix
-        backend:
+      - backend:
           service:
             name: my-harbor-core
             port:
               number: 80
-      - path: /v2/
+        path: /service/
         pathType: Prefix
-        backend:
+      - backend:
           service:
             name: my-harbor-core
             port:
               number: 80
-      - path: /chartrepo/
+        path: /v2/
         pathType: Prefix
-        backend:
+      - backend:
           service:
             name: my-harbor-core
             port:
               number: 80
-      - path: /c/
+        path: /chartrepo/
         pathType: Prefix
-        backend:
+      - backend:
           service:
             name: my-harbor-core
             port:
               number: 80
-      - path: /
+        path: /c/
         pathType: Prefix
-        backend:
+      - backend:
           service:
             name: my-harbor-portal
             port:
               number: 80
-    host: core.harbor.domain
+        path: /
+        pathType: Prefix
+  tls:
+  - hosts:
+    - core.harbor.domain
+    secretName: my-harbor-ingress
```

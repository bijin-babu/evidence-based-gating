# case_001 · Ingress `my-outline-minio`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,12 +2,12 @@
 kind: Ingress
 metadata:
-  name: my-outline-minio
-  namespace: default
+  annotations: null
   labels:
+    app.kubernetes.io/instance: my-outline
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: minio
     helm.sh/chart: minio-7.2.0
-    app.kubernetes.io/instance: my-outline
-    app.kubernetes.io/managed-by: Helm
-  annotations: null
+  name: my-outline-minio
+  namespace: custom-namespace
 spec:
   rules:
@@ -15,9 +15,9 @@
     http:
       paths:
-      - path: /
-        pathType: ImplementationSpecific
-        backend:
+      - backend:
           service:
             name: my-outline-minio
             port:
               name: minio
+        path: /
+        pathType: ImplementationSpecific
```

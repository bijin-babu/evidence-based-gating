# case_001 · Ingress `my-outline-minio`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_clean; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 1 | 0 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 1 | checkov 1 | False |
| 1 | 0 | checkov 0 | True |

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

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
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
</details>

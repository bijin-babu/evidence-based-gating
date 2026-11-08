# case_141 · Ingress `hub`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation) | **DEFER** | P1 namespace changed: $.metadata.namespace |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – review** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,12 +2,13 @@
 kind: Ingress
 metadata:
-  name: hub
   labels:
     app.kubernetes.io/component: hub
+    app.kubernetes.io/instance: my-artifact-hub
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: artifact-hub
+    app.kubernetes.io/version: 1.19.0
     helm.sh/chart: artifact-hub-1.19.0
-    app.kubernetes.io/name: artifact-hub
-    app.kubernetes.io/instance: my-artifact-hub
-    app.kubernetes.io/version: 1.19.0
-    app.kubernetes.io/managed-by: Helm
+  name: hub
+  namespace: hub-namespace
 spec:
   defaultBackend:
```

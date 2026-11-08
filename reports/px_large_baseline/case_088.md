# case_088 · ServiceAccount `my-vpa-updater`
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
@@ -1,12 +1,13 @@
 apiVersion: v1
+automountServiceAccountToken: true
 kind: ServiceAccount
-automountServiceAccountToken: true
 metadata:
+  labels:
+    app.kubernetes.io/component: updater
+    app.kubernetes.io/instance: my-vpa
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: vpa
+    app.kubernetes.io/version: 1.0.0
+    helm.sh/chart: vpa-4.5.0
   name: my-vpa-updater
-  labels:
-    helm.sh/chart: vpa-4.5.0
-    app.kubernetes.io/name: vpa
-    app.kubernetes.io/instance: my-vpa
-    app.kubernetes.io/version: 1.0.0
-    app.kubernetes.io/managed-by: Helm
-    app.kubernetes.io/component: updater
+  namespace: my-namespace
```

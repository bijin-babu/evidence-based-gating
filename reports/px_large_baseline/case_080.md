# case_080 · ServiceAccount `my-lgtm-distributed-loki`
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
@@ -1,12 +1,12 @@
 apiVersion: v1
+automountServiceAccountToken: true
 kind: ServiceAccount
 metadata:
+  labels:
+    app.kubernetes.io/instance: my-lgtm-distributed
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: loki
+    app.kubernetes.io/version: 2.9.6
+    helm.sh/chart: loki-0.79.0
   name: my-lgtm-distributed-loki
-  namespace: default
-  labels:
-    helm.sh/chart: loki-0.79.0
-    app.kubernetes.io/name: loki
-    app.kubernetes.io/instance: my-lgtm-distributed
-    app.kubernetes.io/version: 2.9.6
-    app.kubernetes.io/managed-by: Helm
-automountServiceAccountToken: true
+  namespace: loki-namespace
```

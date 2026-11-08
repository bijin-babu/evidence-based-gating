# case_036 · ServiceAccount `my-outline-redis`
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
@@ -1,11 +1,11 @@
 apiVersion: v1
+automountServiceAccountToken: true
 kind: ServiceAccount
-automountServiceAccountToken: true
 metadata:
-  name: my-outline-redis
-  namespace: default
   labels:
+    app.kubernetes.io/instance: my-outline
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: redis
     helm.sh/chart: redis-15.4.1
-    app.kubernetes.io/instance: my-outline
-    app.kubernetes.io/managed-by: Helm
+  name: my-outline-redis
+  namespace: my-namespace
```

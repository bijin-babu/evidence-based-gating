# case_067 · ServiceAccount `seaweedfs`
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
 metadata:
-  name: seaweedfs
-  namespace: default
   labels:
+    app.kubernetes.io/instance: my-seaweedfs
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: seaweedfs
     helm.sh/chart: seaweedfs-4.0.0
-    app.kubernetes.io/managed-by: Helm
-    app.kubernetes.io/instance: my-seaweedfs
-automountServiceAccountToken: true
+  name: seaweedfs
+  namespace: my-namespace
```

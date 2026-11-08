# case_054 · ServiceAccount `my-stacks-blockchain`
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
@@ -1,13 +1,13 @@
 apiVersion: v1
+automountServiceAccountToken: true
 kind: ServiceAccount
 metadata:
-  name: my-stacks-blockchain
-  namespace: default
   labels:
-    app.kubernetes.io/name: stacks-blockchain
-    helm.sh/chart: stacks-blockchain-2.1.1
+    app.kubernetes.io/component: stacks-blockchain
     app.kubernetes.io/instance: my-stacks-blockchain
     app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: stacks-blockchain
     app.kubernetes.io/version: 2.5.0.0.5
-    app.kubernetes.io/component: stacks-blockchain
-automountServiceAccountToken: true
+    helm.sh/chart: stacks-blockchain-2.1.1
+  name: my-stacks-blockchain
+  namespace: stacks-blockchain
```

# case_087 · ServiceAccount `my-cluster-autoscaler-aws-cluster-autoscaler`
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
   labels:
     app.kubernetes.io/instance: my-cluster-autoscaler
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: aws-cluster-autoscaler
-    app.kubernetes.io/managed-by: Helm
     helm.sh/chart: cluster-autoscaler-9.37.0
   name: my-cluster-autoscaler-aws-cluster-autoscaler
-  namespace: default
-automountServiceAccountToken: true
+  namespace: kube-system
```

# case_087 · ServiceAccount `my-cluster-autoscaler-aws-cluster-autoscaler`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 1 | 0 |
| kics | 2 | 1 |
| kubescape | 0 | 0 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 3 | checkov 1, kics 2, kubescape 0 | False |
| 1 | 1 | checkov 0, kics 1, kubescape 0 | True |
| 2 | 1 | checkov 0, kics 1, kubescape 0 | False |

## What changed

| Path | Type |
|---|---|
| `$.automountServiceAccountToken` | security setting |
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -4,8 +4,8 @@
   labels:
     app.kubernetes.io/instance: my-cluster-autoscaler
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: aws-cluster-autoscaler
-    app.kubernetes.io/managed-by: Helm
     helm.sh/chart: cluster-autoscaler-9.37.0
   name: my-cluster-autoscaler-aws-cluster-autoscaler
-  namespace: default
-automountServiceAccountToken: true
+  namespace: custom-namespace
+automountServiceAccountToken: false
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -4,8 +4,8 @@
   labels:
     app.kubernetes.io/instance: my-cluster-autoscaler
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: aws-cluster-autoscaler
-    app.kubernetes.io/managed-by: Helm
     helm.sh/chart: cluster-autoscaler-9.37.0
   name: my-cluster-autoscaler-aws-cluster-autoscaler
-  namespace: default
-automountServiceAccountToken: true
+  namespace: custom-namespace
+automountServiceAccountToken: false
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
(no change)
```
</details>

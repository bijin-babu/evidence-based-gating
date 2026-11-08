# case_054 · ServiceAccount `my-stacks-blockchain`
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
+  namespace: stacks
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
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
+  namespace: stacks
```
</details>

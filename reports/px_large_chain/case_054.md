# case_054 · ServiceAccount `my-stacks-blockchain`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation) | **DEFER** | P1 labels changed: $.metadata.labels.app.kubernetes.io/version<br>P1 namespace changed: $.metadata.namespace |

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
| `$.metadata.labels.app.kubernetes.io/version` | ⚠️ **not a security setting – review** |
| `$.metadata.namespace` | ⚠️ **not a security setting – review** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,12 +2,12 @@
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
-    app.kubernetes.io/version: 2.5.0.0.5
-    app.kubernetes.io/component: stacks-blockchain
-automountServiceAccountToken: true
+    app.kubernetes.io/name: stacks-blockchain
+    app.kubernetes.io/version: 2.5.0.5
+    helm.sh/chart: stacks-blockchain-2.1.1
+  name: my-stacks-blockchain
+  namespace: my-namespace
+automountServiceAccountToken: false
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,12 +2,12 @@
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
-    app.kubernetes.io/version: 2.5.0.0.5
-    app.kubernetes.io/component: stacks-blockchain
-automountServiceAccountToken: true
+    app.kubernetes.io/name: stacks-blockchain
+    app.kubernetes.io/version: 2.5.0.5
+    helm.sh/chart: stacks-blockchain-2.1.1
+  name: my-stacks-blockchain
+  namespace: my-namespace
+automountServiceAccountToken: false
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
(no change)
```
</details>

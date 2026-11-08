# case_088 · ServiceAccount `my-vpa-updater`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 1 | 0 |
| kics | 1 | 1 |
| kubescape | 0 | 0 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 2 | checkov 1, kics 1, kubescape 0 | False |
| 1 | 1 | checkov 0, kics 1, kubescape 0 | True |
| 2 | 1 | checkov 0, kics 1, kubescape 0 | True |
| 3 | 1 | checkov 0, kics 1, kubescape 0 | False |

## What changed

| Path | Type |
|---|---|
| `$.automountServiceAccountToken` | security setting |
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -1,12 +1,13 @@
 apiVersion: v1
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
+automountServiceAccountToken: false
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -1,12 +1,13 @@
 apiVersion: v1
 kind: ServiceAccount
+metadata:
+  namespace: my-namespace
+  labels:
+    app.kubernetes.io/component: updater
+    app.kubernetes.io/instance: my-vpa
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: vpa
+    app.kubernetes.io/version: 1.0.0
+    helm.sh/chart: vpa-4.5.0
+  name: my-vpa-updater
 automountServiceAccountToken: true
-metadata:
-  name: my-vpa-updater
-  labels:
-    helm.sh/chart: vpa-4.5.0
-    app.kubernetes.io/name: vpa
-    app.kubernetes.io/instance: my-vpa
-    app.kubernetes.io/version: 1.0.0
-    app.kubernetes.io/managed-by: Helm
-    app.kubernetes.io/component: updater
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -2,5 +2,4 @@
 kind: ServiceAccount
 metadata:
-  namespace: my-namespace
   labels:
     app.kubernetes.io/component: updater
@@ -11,3 +10,4 @@
     helm.sh/chart: vpa-4.5.0
   name: my-vpa-updater
-automountServiceAccountToken: true
+  namespace: my-namespace
+automountServiceAccountToken: false
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>

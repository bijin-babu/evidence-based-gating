# case_088 · ServiceAccount `my-vpa-updater`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_clean; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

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
   name: my-vpa-updater
+  namespace: my-namespace
   labels:
+    app.kubernetes.io/component: updater
+    app.kubernetes.io/instance: my-vpa
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: vpa
+    app.kubernetes.io/version: 1.0.0
     helm.sh/chart: vpa-4.5.0
-    app.kubernetes.io/name: vpa
-    app.kubernetes.io/instance: my-vpa
-    app.kubernetes.io/version: 1.0.0
-    app.kubernetes.io/managed-by: Helm
-    app.kubernetes.io/component: updater
+automountServiceAccountToken: true
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -1,12 +1,13 @@
 apiVersion: v1
 kind: ServiceAccount
-automountServiceAccountToken: true
 metadata:
   name: my-vpa-updater
+  namespace: my-namespace
   labels:
+    app.kubernetes.io/component: updater
+    app.kubernetes.io/instance: my-vpa
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: vpa
+    app.kubernetes.io/version: 1.0.0
     helm.sh/chart: vpa-4.5.0
-    app.kubernetes.io/name: vpa
-    app.kubernetes.io/instance: my-vpa
-    app.kubernetes.io/version: 1.0.0
-    app.kubernetes.io/managed-by: Helm
-    app.kubernetes.io/component: updater
+automountServiceAccountToken: true
```
</details>

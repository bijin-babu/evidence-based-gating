# case_141 · Ingress `hub`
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
@@ -2,12 +2,13 @@
 kind: Ingress
 metadata:
-  name: hub
   labels:
     app.kubernetes.io/component: hub
+    app.kubernetes.io/instance: my-artifact-hub
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: artifact-hub
+    app.kubernetes.io/version: 1.19.0
     helm.sh/chart: artifact-hub-1.19.0
-    app.kubernetes.io/name: artifact-hub
-    app.kubernetes.io/instance: my-artifact-hub
-    app.kubernetes.io/version: 1.19.0
-    app.kubernetes.io/managed-by: Helm
+  name: hub
+  namespace: hub-namespace
 spec:
   defaultBackend:
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,12 +2,13 @@
 kind: Ingress
 metadata:
-  name: hub
   labels:
     app.kubernetes.io/component: hub
+    app.kubernetes.io/instance: my-artifact-hub
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: artifact-hub
+    app.kubernetes.io/version: 1.19.0
     helm.sh/chart: artifact-hub-1.19.0
-    app.kubernetes.io/name: artifact-hub
-    app.kubernetes.io/instance: my-artifact-hub
-    app.kubernetes.io/version: 1.19.0
-    app.kubernetes.io/managed-by: Helm
+  name: hub
+  namespace: hub-namespace
 spec:
   defaultBackend:
```
</details>

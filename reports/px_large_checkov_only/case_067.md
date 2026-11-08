# case_067 · ServiceAccount `seaweedfs`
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

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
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
</details>

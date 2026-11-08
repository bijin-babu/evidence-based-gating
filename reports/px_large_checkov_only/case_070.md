# case_070 · ServiceAccount `my-keycloakx`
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
+imagePullSecrets: []
 kind: ServiceAccount
 metadata:
+  labels:
+    app.kubernetes.io/instance: my-keycloakx
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: keycloakx
+    app.kubernetes.io/version: 25.0.0
+    helm.sh/chart: keycloakx-2.5.1
   name: my-keycloakx
-  namespace: default
-  labels:
-    helm.sh/chart: keycloakx-2.5.1
-    app.kubernetes.io/name: keycloakx
-    app.kubernetes.io/instance: my-keycloakx
-    app.kubernetes.io/version: 25.0.0
-    app.kubernetes.io/managed-by: Helm
-imagePullSecrets: []
-automountServiceAccountToken: true
+  namespace: custom-namespace
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -1,13 +1,13 @@
 apiVersion: v1
+automountServiceAccountToken: true
+imagePullSecrets: []
 kind: ServiceAccount
 metadata:
+  labels:
+    app.kubernetes.io/instance: my-keycloakx
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: keycloakx
+    app.kubernetes.io/version: 25.0.0
+    helm.sh/chart: keycloakx-2.5.1
   name: my-keycloakx
-  namespace: default
-  labels:
-    helm.sh/chart: keycloakx-2.5.1
-    app.kubernetes.io/name: keycloakx
-    app.kubernetes.io/instance: my-keycloakx
-    app.kubernetes.io/version: 25.0.0
-    app.kubernetes.io/managed-by: Helm
-imagePullSecrets: []
-automountServiceAccountToken: true
+  namespace: custom-namespace
```
</details>

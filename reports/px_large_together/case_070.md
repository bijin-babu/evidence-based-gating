# case_070 · ServiceAccount `my-keycloakx`
*px_large_together · proposed repair from loop/*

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
| 2 | 1 | checkov 0, kics 1, kubescape 0 | True |
| 3 | 1 | checkov 0, kics 1, kubescape 0 | False |

## What changed

| Path | Type |
|---|---|
| `$.automountServiceAccountToken` | security setting |
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,12 +2,12 @@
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
+  namespace: my-namespace
+automountServiceAccountToken: false
 imagePullSecrets: []
-automountServiceAccountToken: true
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
+  namespace: my-namespace
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -1,5 +1,3 @@
 apiVersion: v1
-automountServiceAccountToken: true
-imagePullSecrets: []
 kind: ServiceAccount
 metadata:
@@ -12,2 +10,4 @@
   name: my-keycloakx
   namespace: my-namespace
+automountServiceAccountToken: false
+imagePullSecrets: []
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>

# case_128 · ServiceAccount `my-cert-manager-startupapicheck`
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
@@ -1,8 +1,5 @@
 apiVersion: v1
 kind: ServiceAccount
-automountServiceAccountToken: true
 metadata:
-  name: my-cert-manager-startupapicheck
-  namespace: default
   annotations:
     helm.sh/hook: post-install
@@ -11,8 +8,11 @@
   labels:
     app: startupapicheck
+    app.kubernetes.io/component: startupapicheck
+    app.kubernetes.io/instance: my-cert-manager
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: startupapicheck
-    app.kubernetes.io/instance: my-cert-manager
-    app.kubernetes.io/component: startupapicheck
     app.kubernetes.io/version: v1.15.3
-    app.kubernetes.io/managed-by: Helm
     helm.sh/chart: cert-manager-v1.15.3
+  name: my-cert-manager-startupapicheck
+  namespace: cert-manager
+automountServiceAccountToken: false
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -1,8 +1,6 @@
 apiVersion: v1
+automountServiceAccountToken: true
 kind: ServiceAccount
-automountServiceAccountToken: true
 metadata:
-  name: my-cert-manager-startupapicheck
-  namespace: default
   annotations:
     helm.sh/hook: post-install
@@ -11,8 +9,10 @@
   labels:
     app: startupapicheck
+    app.kubernetes.io/component: startupapicheck
+    app.kubernetes.io/instance: my-cert-manager
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: startupapicheck
-    app.kubernetes.io/instance: my-cert-manager
-    app.kubernetes.io/component: startupapicheck
     app.kubernetes.io/version: v1.15.3
-    app.kubernetes.io/managed-by: Helm
     helm.sh/chart: cert-manager-v1.15.3
+  name: my-cert-manager-startupapicheck
+  namespace: cert-manager
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -1,4 +1,3 @@
 apiVersion: v1
-automountServiceAccountToken: true
 kind: ServiceAccount
 metadata:
@@ -17,2 +16,3 @@
   name: my-cert-manager-startupapicheck
   namespace: cert-manager
+automountServiceAccountToken: false
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>

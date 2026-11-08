# case_126 · ServiceAccount `argocd-notifications-controller`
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
@@ -1,14 +1,14 @@
 apiVersion: v1
 kind: ServiceAccount
-automountServiceAccountToken: true
 metadata:
-  name: argocd-notifications-controller
-  namespace: default
   labels:
-    helm.sh/chart: argo-cd-7.5.2
+    app.kubernetes.io/component: notifications-controller
+    app.kubernetes.io/instance: my-argo-cd
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: argocd-notifications-controller
-    app.kubernetes.io/instance: my-argo-cd
-    app.kubernetes.io/component: notifications-controller
-    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/part-of: argocd
     app.kubernetes.io/version: v2.12.3
+    helm.sh/chart: argo-cd-7.5.2
+  name: argocd-notifications-controller
+  namespace: argocd
+automountServiceAccountToken: false
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -1,14 +1,14 @@
 apiVersion: v1
+automountServiceAccountToken: true
 kind: ServiceAccount
-automountServiceAccountToken: true
 metadata:
-  name: argocd-notifications-controller
-  namespace: default
   labels:
-    helm.sh/chart: argo-cd-7.5.2
+    app.kubernetes.io/component: notifications-controller
+    app.kubernetes.io/instance: my-argo-cd
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: argocd-notifications-controller
-    app.kubernetes.io/instance: my-argo-cd
-    app.kubernetes.io/component: notifications-controller
-    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/part-of: argocd
     app.kubernetes.io/version: v2.12.3
+    helm.sh/chart: argo-cd-7.5.2
+  name: argocd-notifications-controller
+  namespace: argocd
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -1,5 +1,5 @@
 apiVersion: v1
-automountServiceAccountToken: true
 kind: ServiceAccount
+automountServiceAccountToken: false
 metadata:
   labels:
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -1,5 +1,4 @@
 apiVersion: v1
 kind: ServiceAccount
-automountServiceAccountToken: false
 metadata:
   labels:
@@ -13,2 +12,3 @@
   name: argocd-notifications-controller
   namespace: argocd
+automountServiceAccountToken: false
```
</details>

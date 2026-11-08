# case_126 · ServiceAccount `argocd-notifications-controller`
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

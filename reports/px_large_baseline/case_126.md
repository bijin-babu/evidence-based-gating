# case_126 · ServiceAccount `argocd-notifications-controller`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace |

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

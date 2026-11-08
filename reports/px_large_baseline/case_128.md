# case_128 · ServiceAccount `my-cert-manager-startupapicheck`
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

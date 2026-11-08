# case_070 · ServiceAccount `my-keycloakx`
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
@@ -1,13 +1,12 @@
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
```

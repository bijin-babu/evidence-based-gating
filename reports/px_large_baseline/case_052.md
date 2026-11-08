# case_052 · Service `onepassword-connect`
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
@@ -2,20 +2,20 @@
 kind: Service
 metadata:
-  name: onepassword-connect
-  namespace: default
   labels:
     app.kubernetes.io/component: connect
+    app.kubernetes.io/instance: my-connect
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: connect
+    app.kubernetes.io/version: 1.7.3
     helm.sh/chart: connect-1.16.0
-    app.kubernetes.io/name: connect
-    app.kubernetes.io/instance: my-connect
-    app.kubernetes.io/version: 1.7.3
-    app.kubernetes.io/managed-by: Helm
+  name: onepassword-connect
+  namespace: custom-namespace
 spec:
-  type: NodePort
+  ports:
+  - name: connect-sync
+    port: 8081
+  - name: connect-api
+    port: 8080
   selector:
     app: onepassword-connect
-  ports:
-  - port: 8081
-    name: connect-sync
-  - port: 8080
-    name: connect-api
+  type: NodePort
```

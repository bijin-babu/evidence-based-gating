# case_052 · Service `onepassword-connect`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 ports changed: $.spec.ports[0].targetPort, $.spec.ports[1].targetPort<br>P1 selector changed: $.spec.selector.app, $.spec.selector.app.kubernetes.io/instance (+1 more)<br>P1 changed outside security settings: $.spec.type |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 1 | 0 |
| kics | 4 | 2 |
| kubescape | 1 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 6 | checkov 1, kics 4, kubescape 1 | False |
| 1 | 3 | checkov 0, kics 2, kubescape 1 | True |
| 2 | 3 | checkov 0, kics 2, kubescape 1 | True |
| 3 | 3 | checkov 0, kics 2, kubescape 1 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.ports[0].targetPort` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.ports[1].targetPort` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.selector.app` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.selector.app.kubernetes.io/instance` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.selector.app.kubernetes.io/name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.type` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,20 +2,23 @@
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
+  name: onepassword-connect
+  namespace: custom-namespace
+spec:
+  ports:
+  - name: connect-sync
+    port: 8081
+    targetPort: 8081
+  - name: connect-api
+    port: 8080
+    targetPort: 8080
+  selector:
+    app.kubernetes.io/instance: my-connect
     app.kubernetes.io/name: connect
-    app.kubernetes.io/instance: my-connect
-    app.kubernetes.io/version: 1.7.3
-    app.kubernetes.io/managed-by: Helm
-spec:
-  type: NodePort
-  selector:
-    app: onepassword-connect
-  ports:
-  - port: 8081
-    name: connect-sync
-  - port: 8080
-    name: connect-api
+  type: ClusterIP
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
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
+  type: ClusterIP
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -18,4 +18,5 @@
     port: 8080
   selector:
-    app: onepassword-connect
+    app.kubernetes.io/name: connect
+    app.kubernetes.io/instance: my-connect
   type: ClusterIP
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -15,8 +15,10 @@
   - name: connect-sync
     port: 8081
+    targetPort: 8081
   - name: connect-api
     port: 8080
+    targetPort: 8080
   selector:
+    app.kubernetes.io/instance: my-connect
     app.kubernetes.io/name: connect
-    app.kubernetes.io/instance: my-connect
   type: ClusterIP
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
(no change)
```
</details>

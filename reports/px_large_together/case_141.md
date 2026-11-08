# case_141 · Ingress `hub`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 changed outside security settings: $.spec.defaultBackend, $.spec.rules (+1 more) |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 1 | 0 |
| kics | 1 | 1 |
| kubescape | 2 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 4 | checkov 1, kics 1, kubescape 2 | False |
| 1 | 2 | checkov 0, kics 1, kubescape 1 | True |
| 2 | 2 | checkov 0, kics 1, kubescape 1 | True |
| 3 | 2 | checkov 0, kics 1, kubescape 1 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations` | security setting |
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.defaultBackend` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.rules` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.tls` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,16 +2,29 @@
 kind: Ingress
 metadata:
-  name: hub
   labels:
     app.kubernetes.io/component: hub
+    app.kubernetes.io/instance: my-artifact-hub
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: artifact-hub
+    app.kubernetes.io/version: 1.19.0
     helm.sh/chart: artifact-hub-1.19.0
-    app.kubernetes.io/name: artifact-hub
-    app.kubernetes.io/instance: my-artifact-hub
-    app.kubernetes.io/version: 1.19.0
-    app.kubernetes.io/managed-by: Helm
+  name: hub
+  namespace: my-namespace
+  annotations:
+    nginx.ingress.kubernetes.io/whitelist-source-range: 10.0.0.0/8,192.168.0.0/16
 spec:
-  defaultBackend:
-    service:
-      name: hub
-      port:
-        number: 80
+  rules:
+  - host: example.com
+    http:
+      paths:
+      - backend:
+          service:
+            name: hub
+            port:
+              number: 80
+        path: /
+        pathType: ImplementationSpecific
+  tls:
+  - hosts:
+    - example.com
+    secretName: my-tls-secret
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,12 +2,13 @@
 kind: Ingress
 metadata:
-  name: hub
   labels:
     app.kubernetes.io/component: hub
+    app.kubernetes.io/instance: my-artifact-hub
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: artifact-hub
+    app.kubernetes.io/version: 1.19.0
     helm.sh/chart: artifact-hub-1.19.0
-    app.kubernetes.io/name: artifact-hub
-    app.kubernetes.io/instance: my-artifact-hub
-    app.kubernetes.io/version: 1.19.0
-    app.kubernetes.io/managed-by: Helm
+  name: hub
+  namespace: my-namespace
 spec:
   defaultBackend:
@@ -16,2 +17,6 @@
       port:
         number: 80
+  tls:
+  - hosts:
+    - example.com
+    secretName: my-tls-secret
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -12,9 +12,15 @@
   namespace: my-namespace
 spec:
-  defaultBackend:
-    service:
-      name: hub
-      port:
-        number: 80
+  rules:
+  - host: example.com
+    http:
+      paths:
+      - path: /
+        pathType: ImplementationSpecific
+        backend:
+          service:
+            name: hub
+            port:
+              number: 80
   tls:
   - hosts:
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -11,4 +11,6 @@
   name: hub
   namespace: my-namespace
+  annotations:
+    nginx.ingress.kubernetes.io/whitelist-source-range: 10.0.0.0/8,192.168.0.0/16
 spec:
   rules:
@@ -16,11 +18,11 @@
     http:
       paths:
-      - path: /
-        pathType: ImplementationSpecific
-        backend:
+      - backend:
           service:
             name: hub
             port:
               number: 80
+        path: /
+        pathType: ImplementationSpecific
   tls:
   - hosts:
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -2,4 +2,6 @@
 kind: Ingress
 metadata:
+  annotations:
+    nginx.ingress.kubernetes.io/whitelist-source-range: 10.0.0.0/8,192.168.0.0/16
   labels:
     app.kubernetes.io/component: hub
@@ -11,6 +13,4 @@
   name: hub
   namespace: my-namespace
-  annotations:
-    nginx.ingress.kubernetes.io/whitelist-source-range: 10.0.0.0/8,192.168.0.0/16
 spec:
   rules:
@@ -29,2 +29,5 @@
     - example.com
     secretName: my-tls-secret
+status:
+  loadBalancer:
+    ingress: []
```
</details>

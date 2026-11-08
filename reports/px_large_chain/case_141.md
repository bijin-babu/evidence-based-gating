# case_141 · Ingress `hub`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 changed outside security settings: $.spec.defaultBackend, $.spec.rules (+2 more) |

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
| 3 | 2 | checkov 0, kics 1, kubescape 1 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations` | security setting |
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.defaultBackend` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.rules` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.tls` | ⚠️ **not a security setting – blocks gate v2** |
| `$.status` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,16 +2,33 @@
 kind: Ingress
 metadata:
-  name: hub
+  annotations:
+    nginx.ingress.kubernetes.io/whitelist-source-range: 10.0.0.0/8,192.168.0.0/16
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
-  defaultBackend:
-    service:
-      name: hub
-      port:
-        number: 80
+  rules:
+  - host: my-artifact-hub.example.com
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
+    - my-artifact-hub.example.com
+    secretName: tls-secret
+status:
+  loadBalancer:
+    ingress:
+    - ip: 192.168.1.100
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,16 +2,29 @@
 kind: Ingress
 metadata:
-  name: hub
+  annotations:
+    nginx.ingress.kubernetes.io/whitelist-source-range: 10.0.0.0/8,192.168.0.0/16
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
-  defaultBackend:
-    service:
-      name: hub
-      port:
-        number: 80
+  tls:
+  - hosts:
+    - my-artifact-hub.example.com
+    secretName: tls-secret
+  rules:
+  - host: my-artifact-hub.example.com
+    http:
+      paths:
+      - path: /
+        pathType: Prefix
+        backend:
+          service:
+            name: hub
+            port:
+              number: 80
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -14,17 +14,21 @@
   namespace: my-namespace
 spec:
+  rules:
+  - host: my-artifact-hub.example.com
+    http:
+      paths:
+      - backend:
+          service:
+            name: hub
+            port:
+              number: 80
+        path: /
+        pathType: ImplementationSpecific
   tls:
   - hosts:
     - my-artifact-hub.example.com
     secretName: tls-secret
-  rules:
-  - host: my-artifact-hub.example.com
-    http:
-      paths:
-      - path: /
-        pathType: Prefix
-        backend:
-          service:
-            name: hub
-            port:
-              number: 80
+status:
+  loadBalancer:
+    ingress:
+    - ip: 192.168.1.100
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>

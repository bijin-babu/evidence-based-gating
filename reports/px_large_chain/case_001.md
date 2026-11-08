# case_001 · Ingress `my-outline-minio`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 changed outside security settings: $.spec.rules[0].http.paths[0].backend.service.port.name, $.spec.rules[0].http.paths[0].backend.service.port.number (+1 more) |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 1 | 0 |
| kics | 2 | 1 |
| kubescape | 2 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 5 | checkov 1, kics 2, kubescape 2 | False |
| 1 | 2 | checkov 0, kics 1, kubescape 1 | True |
| 2 | 2 | checkov 0, kics 1, kubescape 1 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations` | security setting |
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.rules[0].http.paths[0].backend.service.port.name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.rules[0].http.paths[0].backend.service.port.number` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.tls` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,12 +2,15 @@
 kind: Ingress
 metadata:
-  name: my-outline-minio
-  namespace: default
+  annotations:
+    nginx.ingress.kubernetes.io/proxy-body-size: 50m
+    nginx.ingress.kubernetes.io/proxy-read-timeout: '900'
+    nginx.ingress.kubernetes.io/proxy-send-timeout: '900'
   labels:
+    app.kubernetes.io/instance: my-outline
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: minio
     helm.sh/chart: minio-7.2.0
-    app.kubernetes.io/instance: my-outline
-    app.kubernetes.io/managed-by: Helm
-  annotations: null
+  name: my-outline-minio
+  namespace: custom-namespace
 spec:
   rules:
@@ -15,9 +18,13 @@
     http:
       paths:
-      - path: /
-        pathType: ImplementationSpecific
-        backend:
+      - backend:
           service:
             name: my-outline-minio
             port:
-              name: minio
+              number: 9000
+        path: /
+        pathType: ImplementationSpecific
+  tls:
+  - hosts:
+    - data.outline.yourdomain.tld
+    secretName: my-outline-tls
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,22 +2,29 @@
 kind: Ingress
 metadata:
-  name: my-outline-minio
-  namespace: default
+  annotations:
+    nginx.ingress.kubernetes.io/proxy-body-size: 50m
+    nginx.ingress.kubernetes.io/proxy-read-timeout: '900'
+    nginx.ingress.kubernetes.io/proxy-send-timeout: '900'
   labels:
+    app.kubernetes.io/instance: my-outline
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: minio
     helm.sh/chart: minio-7.2.0
-    app.kubernetes.io/instance: my-outline
-    app.kubernetes.io/managed-by: Helm
-  annotations: null
+  name: my-outline-minio
+  namespace: custom-namespace
 spec:
+  tls:
+  - hosts:
+    - data.outline.yourdomain.tld
+    secretName: my-outline-tls
   rules:
   - host: data.outline.yourdomain.tld
     http:
       paths:
-      - path: /
-        pathType: ImplementationSpecific
-        backend:
+      - backend:
           service:
             name: my-outline-minio
             port:
-              name: minio
+              number: 9000
+        path: /
+        pathType: ImplementationSpecific
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -14,8 +14,4 @@
   namespace: custom-namespace
 spec:
-  tls:
-  - hosts:
-    - data.outline.yourdomain.tld
-    secretName: my-outline-tls
   rules:
   - host: data.outline.yourdomain.tld
@@ -29,2 +25,6 @@
         path: /
         pathType: ImplementationSpecific
+  tls:
+  - hosts:
+    - data.outline.yourdomain.tld
+    secretName: my-outline-tls
```
</details>

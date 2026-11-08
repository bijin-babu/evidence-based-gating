# case_090 · Ingress `my-apim3-api-portal`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 changed outside security settings: $.spec.rules[0].http.paths[0].backend.service.port.number, $.spec.rules[0].http.paths[0].pathType (+2 more) |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 2 | 0 |
| kics | 1 | 1 |
| kubescape | 2 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 5 | checkov 2, kics 1, kubescape 2 | False |
| 1 | 2 | checkov 0, kics 1, kubescape 1 | True |
| 2 | 2 | checkov 0, kics 1, kubescape 1 | True |
| 3 | 2 | checkov 0, kics 1, kubescape 1 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations.nginx.ingress.kubernetes.io/configuration-snippet` | security setting |
| `$.metadata.annotations.nginx.ingress.kubernetes.io/force-ssl-redirect` | security setting |
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.rules[0].http.paths[0].backend.service.port.number` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.rules[0].http.paths[0].pathType` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.tls` | ⚠️ **not a security setting – blocks gate v2** |
| `$.status` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,21 +2,16 @@
 kind: Ingress
 metadata:
-  name: my-apim3-api-portal
-  labels:
-    app.kubernetes.io/name: apim3
-    app.kubernetes.io/instance: my-apim3
-    app.kubernetes.io/version: 4.4.9
-    app.kubernetes.io/component: api
-    app.kubernetes.io/managed-by: Helm
-    helm.sh/chart: apim3-4.4.9
   annotations:
     kubernetes.io/ingress.class: nginx
-    nginx.ingress.kubernetes.io/configuration-snippet: 'etag on;
-
-      proxy_pass_header ETag;
-
-      proxy_set_header if-match "";
-
-      '
+    nginx.ingress.kubernetes.io/force-ssl-redirect: 'true'
+  labels:
+    app.kubernetes.io/component: api
+    app.kubernetes.io/instance: my-apim3
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: apim3
+    app.kubernetes.io/version: 4.4.9
+    helm.sh/chart: apim3-4.4.9
+  name: my-apim3-api-portal
+  namespace: custom-namespace
 spec:
   rules:
@@ -24,9 +19,16 @@
     http:
       paths:
-      - pathType: Prefix
-        path: /portal
-        backend:
+      - backend:
           service:
             name: my-apim3-api
             port:
-              number: 83
+              number: 80
+        path: /portal
+        pathType: ImplementationSpecific
+  tls:
+  - hosts:
+    - apim.example.com
+    secretName: my-tls-secret
+status:
+  loadBalancer:
+    ingress: []
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,31 +2,31 @@
 kind: Ingress
 metadata:
-  name: my-apim3-api-portal
-  labels:
-    app.kubernetes.io/name: apim3
-    app.kubernetes.io/instance: my-apim3
-    app.kubernetes.io/version: 4.4.9
-    app.kubernetes.io/component: api
-    app.kubernetes.io/managed-by: Helm
-    helm.sh/chart: apim3-4.4.9
   annotations:
     kubernetes.io/ingress.class: nginx
-    nginx.ingress.kubernetes.io/configuration-snippet: 'etag on;
-
-      proxy_pass_header ETag;
-
-      proxy_set_header if-match "";
-
-      '
+    nginx.ingress.kubernetes.io/ssl-redirect: 'true'
+    nginx.ingress.kubernetes.io/force-ssl-redirect: 'true'
+  labels:
+    app.kubernetes.io/component: api
+    app.kubernetes.io/instance: my-apim3
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: apim3
+    app.kubernetes.io/version: 4.4.9
+    helm.sh/chart: apim3-4.4.9
+  name: my-apim3-api-portal
+  namespace: custom-namespace
 spec:
+  tls:
+  - hosts:
+    - apim.example.com
+    secretName: my-tls-secret
   rules:
   - host: apim.example.com
     http:
       paths:
-      - pathType: Prefix
-        path: /portal
-        backend:
+      - backend:
           service:
             name: my-apim3-api
             port:
               number: 83
+        path: /portal
+        pathType: ImplementationSpecific
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -4,5 +4,4 @@
   annotations:
     kubernetes.io/ingress.class: nginx
-    nginx.ingress.kubernetes.io/ssl-redirect: 'true'
     nginx.ingress.kubernetes.io/force-ssl-redirect: 'true'
   labels:
@@ -16,8 +15,4 @@
   namespace: custom-namespace
 spec:
-  tls:
-  - hosts:
-    - apim.example.com
-    secretName: my-tls-secret
   rules:
   - host: apim.example.com
@@ -28,5 +23,9 @@
             name: my-apim3-api
             port:
-              number: 83
+              number: 80
         path: /portal
         pathType: ImplementationSpecific
+  tls:
+  - hosts:
+    - apim.example.com
+    secretName: my-tls-secret
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -30,2 +30,5 @@
     - apim.example.com
     secretName: my-tls-secret
+status:
+  loadBalancer:
+    ingress: []
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
(no change)
```
</details>

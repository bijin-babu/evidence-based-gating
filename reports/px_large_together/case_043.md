# case_043 · Ingress `my-harbor-ingress`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 changed outside security settings: $.spec.tls[0].secretName |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 1 | 0 |
| kics | 1 | 1 |
| kubescape | 1 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 3 | checkov 1, kics 1, kubescape 1 | False |
| 1 | 2 | checkov 0, kics 1, kubescape 1 | True |
| 2 | 2 | checkov 0, kics 1, kubescape 1 | True |
| 3 | 2 | checkov 0, kics 1, kubescape 1 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations.ingress.kubernetes.io/proxy-body-size` | security setting |
| `$.metadata.annotations.ingress.kubernetes.io/ssl-redirect` | security setting |
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.tls[0].secretName` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,69 +2,68 @@
 kind: Ingress
 metadata:
-  name: my-harbor-ingress
+  annotations:
+    nginx.ingress.kubernetes.io/proxy-body-size: '0'
+    nginx.ingress.kubernetes.io/ssl-redirect: 'true'
   labels:
+    app: harbor
+    app.kubernetes.io/instance: my-harbor
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: harbor
+    app.kubernetes.io/part-of: harbor
+    app.kubernetes.io/version: 2.11.1
+    chart: harbor
     heritage: Helm
     release: my-harbor
-    chart: harbor
-    app: harbor
-    app.kubernetes.io/instance: my-harbor
-    app.kubernetes.io/name: harbor
-    app.kubernetes.io/managed-by: Helm
-    app.kubernetes.io/part-of: harbor
-    app.kubernetes.io/version: 2.11.1
-  annotations:
-    ingress.kubernetes.io/proxy-body-size: '0'
-    ingress.kubernetes.io/ssl-redirect: 'true'
-    nginx.ingress.kubernetes.io/proxy-body-size: '0'
-    nginx.ingress.kubernetes.io/ssl-redirect: 'true'
+  name: my-harbor-ingress
+  namespace: harbor-namespace
 spec:
-  tls:
-  - secretName: my-harbor-ingress
-    hosts:
-    - core.harbor.domain
   rules:
-  - http:
+  - host: core.harbor.domain
+    http:
       paths:
-      - path: /api/
-        pathType: Prefix
-        backend:
+      - backend:
           service:
             name: my-harbor-core
             port:
               number: 80
-      - path: /service/
+        path: /api/
         pathType: Prefix
-        backend:
+      - backend:
           service:
             name: my-harbor-core
             port:
               number: 80
-      - path: /v2/
+        path: /service/
         pathType: Prefix
-        backend:
+      - backend:
           service:
             name: my-harbor-core
             port:
               number: 80
-      - path: /chartrepo/
+        path: /v2/
         pathType: Prefix
-        backend:
+      - backend:
           service:
             name: my-harbor-core
             port:
               number: 80
-      - path: /c/
+        path: /chartrepo/
         pathType: Prefix
-        backend:
+      - backend:
           service:
             name: my-harbor-core
             port:
               number: 80
-      - path: /
+        path: /c/
         pathType: Prefix
-        backend:
+      - backend:
           service:
             name: my-harbor-portal
             port:
               number: 80
-    host: core.harbor.domain
+        path: /
+        pathType: Prefix
+  tls:
+  - hosts:
+    - core.harbor.domain
+    secretName: my-harbor-ingress-tls
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,15 +2,4 @@
 kind: Ingress
 metadata:
-  name: my-harbor-ingress
-  labels:
-    heritage: Helm
-    release: my-harbor
-    chart: harbor
-    app: harbor
-    app.kubernetes.io/instance: my-harbor
-    app.kubernetes.io/name: harbor
-    app.kubernetes.io/managed-by: Helm
-    app.kubernetes.io/part-of: harbor
-    app.kubernetes.io/version: 2.11.1
   annotations:
     ingress.kubernetes.io/proxy-body-size: '0'
@@ -18,53 +7,65 @@
     nginx.ingress.kubernetes.io/proxy-body-size: '0'
     nginx.ingress.kubernetes.io/ssl-redirect: 'true'
+  labels:
+    app: harbor
+    app.kubernetes.io/instance: my-harbor
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: harbor
+    app.kubernetes.io/part-of: harbor
+    app.kubernetes.io/version: 2.11.1
+    chart: harbor
+    heritage: Helm
+    release: my-harbor
+  name: my-harbor-ingress
+  namespace: harbor-namespace
 spec:
-  tls:
-  - secretName: my-harbor-ingress
-    hosts:
-    - core.harbor.domain
   rules:
-  - http:
+  - host: core.harbor.domain
+    http:
       paths:
-      - path: /api/
-        pathType: Prefix
-        backend:
+      - backend:
           service:
             name: my-harbor-core
             port:
               number: 80
-      - path: /service/
+        path: /api/
         pathType: Prefix
-        backend:
+      - backend:
           service:
             name: my-harbor-core
             port:
               number: 80
-      - path: /v2/
+        path: /service/
         pathType: Prefix
-        backend:
+      - backend:
           service:
             name: my-harbor-core
             port:
               number: 80
-      - path: /chartrepo/
+        path: /v2/
         pathType: Prefix
-        backend:
+      - backend:
           service:
             name: my-harbor-core
             port:
               number: 80
-      - path: /c/
+        path: /chartrepo/
         pathType: Prefix
-        backend:
+      - backend:
           service:
             name: my-harbor-core
             port:
               number: 80
-      - path: /
+        path: /c/
         pathType: Prefix
-        backend:
+      - backend:
           service:
             name: my-harbor-portal
             port:
               number: 80
-    host: core.harbor.domain
+        path: /
+        pathType: Prefix
+  tls:
+  - hosts:
+    - core.harbor.domain
+    secretName: my-harbor-ingress
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -3,6 +3,4 @@
 metadata:
   annotations:
-    ingress.kubernetes.io/proxy-body-size: '0'
-    ingress.kubernetes.io/ssl-redirect: 'true'
     nginx.ingress.kubernetes.io/proxy-body-size: '0'
     nginx.ingress.kubernetes.io/ssl-redirect: 'true'
@@ -69,3 +67,3 @@
   - hosts:
     - core.harbor.domain
-    secretName: my-harbor-ingress
+    secretName: my-harbor-ingress-tls
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>

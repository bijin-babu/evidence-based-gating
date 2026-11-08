# case_043 · Ingress `my-harbor-ingress`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_clean; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 1 | 0 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 1 | checkov 1 | False |
| 1 | 0 | checkov 0 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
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
+  namespace: harbor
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
+  namespace: harbor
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

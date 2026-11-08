# case_026 · Ingress `my-okteto-cluster-endpoint`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 changed outside security settings: $.spec.rules[0].http.paths[0].pathType |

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
| 2 | 2 | checkov 0, kics 1, kubescape 1 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.rules[0].http.paths[0].pathType` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,30 +2,31 @@
 kind: Ingress
 metadata:
-  name: my-okteto-cluster-endpoint
+  annotations:
+    nginx.ingress.kubernetes.io/backend-protocol: HTTPS
+    nginx.ingress.kubernetes.io/proxy-ssl-server-name: 'on'
   labels:
-    app.kubernetes.io/name: my-okteto-cluster-endpoint
-    helm.sh/chart: okteto-1.24.2
+    app.kubernetes.io/component: cluster-endpoint
     app.kubernetes.io/instance: my-okteto
     app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: my-okteto-cluster-endpoint
     app.kubernetes.io/part-of: okteto
-    app.kubernetes.io/component: cluster-endpoint
-  annotations:
-    nginx.ingress.kubernetes.io/proxy-ssl-server-name: 'on'
-    nginx.ingress.kubernetes.io/backend-protocol: HTTPS
+    helm.sh/chart: okteto-1.24.2
+  name: my-okteto-cluster-endpoint
+  namespace: custom-namespace
 spec:
   ingressClassName: okteto-controlplane-nginx
+  rules:
+  - host: kubernetes.localtest.me
+    http:
+      paths:
+      - backend:
+          service:
+            name: my-okteto-cluster-endpoint
+            port:
+              number: 443
+        path: /
+        pathType: ImplementationSpecific
   tls:
   - hosts:
     - kubernetes.localtest.me
     secretName: default-ssl-certificate-selfsigned
-  rules:
-  - host: kubernetes.localtest.me
-    http:
-      paths:
-      - path: /
-        pathType: Prefix
-        backend:
-          service:
-            name: my-okteto-cluster-endpoint
-            port:
-              number: 443
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,30 +2,31 @@
 kind: Ingress
 metadata:
-  name: my-okteto-cluster-endpoint
+  annotations:
+    nginx.ingress.kubernetes.io/backend-protocol: HTTPS
+    nginx.ingress.kubernetes.io/proxy-ssl-server-name: 'on'
   labels:
-    app.kubernetes.io/name: my-okteto-cluster-endpoint
-    helm.sh/chart: okteto-1.24.2
+    app.kubernetes.io/component: cluster-endpoint
     app.kubernetes.io/instance: my-okteto
     app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: my-okteto-cluster-endpoint
     app.kubernetes.io/part-of: okteto
-    app.kubernetes.io/component: cluster-endpoint
-  annotations:
-    nginx.ingress.kubernetes.io/proxy-ssl-server-name: 'on'
-    nginx.ingress.kubernetes.io/backend-protocol: HTTPS
+    helm.sh/chart: okteto-1.24.2
+  name: my-okteto-cluster-endpoint
+  namespace: custom-namespace
 spec:
   ingressClassName: okteto-controlplane-nginx
+  rules:
+  - host: kubernetes.localtest.me
+    http:
+      paths:
+      - backend:
+          service:
+            name: my-okteto-cluster-endpoint
+            port:
+              number: 443
+        path: /
+        pathType: ImplementationSpecific
   tls:
   - hosts:
     - kubernetes.localtest.me
     secretName: default-ssl-certificate-selfsigned
-  rules:
-  - host: kubernetes.localtest.me
-    http:
-      paths:
-      - path: /
-        pathType: Prefix
-        backend:
-          service:
-            name: my-okteto-cluster-endpoint
-            port:
-              number: 443
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
(no change)
```
</details>

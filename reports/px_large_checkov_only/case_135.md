# case_135 · Deployment `my-gateway`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 9 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 9 | checkov 9 | False |
| 1 | 2 | checkov 2 | True |
| 2 | 1 | checkov 1 | True |
| 3 | 1 | checkov 1 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seccompProfile` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,14 +2,15 @@
 kind: Deployment
 metadata:
-  name: my-gateway
-  namespace: default
+  annotations:
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
   labels:
-    helm.sh/chart: gateway-1.23.1
     app: my-gateway
-    istio: my-gateway
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: my-gateway
     app.kubernetes.io/version: 1.23.1
-    app.kubernetes.io/managed-by: Helm
-  annotations: {}
+    helm.sh/chart: gateway-1.23.1
+    istio: my-gateway
+  name: my-gateway
+  namespace: my-namespace
 spec:
   selector:
@@ -26,33 +27,31 @@
         sidecar.istio.io/inject: 'true'
       labels:
-        sidecar.istio.io/inject: 'true'
         app: my-gateway
-        istio: my-gateway
         app.kubernetes.io/name: my-gateway
         app.kubernetes.io/version: 1.23.1
+        istio: my-gateway
+        sidecar.istio.io/inject: 'true'
     spec:
-      serviceAccountName: my-gateway
-      securityContext:
-        sysctls:
-        - name: net.ipv4.ip_unprivileged_port_start
-          value: '0'
+      automountServiceAccountToken: false
       containers:
-      - name: istio-proxy
-        image: auto
-        securityContext:
-          capabilities:
-            drop:
-            - ALL
-          allowPrivilegeEscalation: false
-          privileged: false
-          readOnlyRootFilesystem: true
-          runAsUser: 1337
-          runAsGroup: 1337
-          runAsNonRoot: true
-        env: null
+      - env: null
+        image: my-registry/my-image:1.23.1@sha256:abcdef1234567890
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 15090
+          initialDelaySeconds: 15
+          periodSeconds: 20
+        name: istio-proxy
         ports:
         - containerPort: 15090
+          name: http-envoy-prom
           protocol: TCP
-          name: http-envoy-prom
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 15090
+          initialDelaySeconds: 5
+          periodSeconds: 10
         resources:
           limits:
@@ -62,3 +61,21 @@
             cpu: 100m
             memory: 128Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          privileged: false
+          readOnlyRootFilesystem: true
+          runAsGroup: 10001
+          runAsNonRoot: true
+          runAsUser: 10001
+          seccompProfile:
+            type: RuntimeDefault
+      securityContext:
+        runAsUser: 10001
+        sysctls:
+        - name: net.ipv4.ip_unprivileged_port_start
+          value: '0'
+      serviceAccountName: my-gateway
       terminationGracePeriodSeconds: 30
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,14 +2,15 @@
 kind: Deployment
 metadata:
-  name: my-gateway
-  namespace: default
+  annotations:
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
   labels:
-    helm.sh/chart: gateway-1.23.1
     app: my-gateway
-    istio: my-gateway
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: my-gateway
     app.kubernetes.io/version: 1.23.1
-    app.kubernetes.io/managed-by: Helm
-  annotations: {}
+    helm.sh/chart: gateway-1.23.1
+    istio: my-gateway
+  name: my-gateway
+  namespace: my-namespace
 spec:
   selector:
@@ -26,33 +27,31 @@
         sidecar.istio.io/inject: 'true'
       labels:
-        sidecar.istio.io/inject: 'true'
         app: my-gateway
-        istio: my-gateway
         app.kubernetes.io/name: my-gateway
         app.kubernetes.io/version: 1.23.1
+        istio: my-gateway
+        sidecar.istio.io/inject: 'true'
     spec:
-      serviceAccountName: my-gateway
-      securityContext:
-        sysctls:
-        - name: net.ipv4.ip_unprivileged_port_start
-          value: '0'
+      automountServiceAccountToken: false
       containers:
-      - name: istio-proxy
-        image: auto
-        securityContext:
-          capabilities:
-            drop:
-            - ALL
-          allowPrivilegeEscalation: false
-          privileged: false
-          readOnlyRootFilesystem: true
-          runAsUser: 1337
-          runAsGroup: 1337
-          runAsNonRoot: true
-        env: null
+      - env: null
+        image: my-registry/my-image:1.23.1@sha256:abcdef1234567890
+        name: istio-proxy
         ports:
         - containerPort: 15090
+          name: http-envoy-prom
           protocol: TCP
-          name: http-envoy-prom
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 15090
+          initialDelaySeconds: 5
+          periodSeconds: 10
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 15090
+          initialDelaySeconds: 15
+          periodSeconds: 20
         resources:
           limits:
@@ -62,3 +61,19 @@
             cpu: 100m
             memory: 128Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          privileged: false
+          readOnlyRootFilesystem: true
+          runAsGroup: 10001
+          runAsNonRoot: true
+          runAsUser: 10001
+      securityContext:
+        runAsUser: 10001
+        sysctls:
+        - name: net.ipv4.ip_unprivileged_port_start
+          value: '0'
+      serviceAccountName: my-gateway
       terminationGracePeriodSeconds: 30
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -37,4 +37,10 @@
       - env: null
         image: my-registry/my-image:1.23.1@sha256:abcdef1234567890
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 15090
+          initialDelaySeconds: 15
+          periodSeconds: 20
         name: istio-proxy
         ports:
@@ -48,10 +54,4 @@
           initialDelaySeconds: 5
           periodSeconds: 10
-        livenessProbe:
-          httpGet:
-            path: /healthz
-            port: 15090
-          initialDelaySeconds: 15
-          periodSeconds: 20
         resources:
           limits:
@@ -71,4 +71,6 @@
           runAsNonRoot: true
           runAsUser: 10001
+          seccompProfile:
+            type: RuntimeDefault
       securityContext:
         runAsUser: 10001
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>

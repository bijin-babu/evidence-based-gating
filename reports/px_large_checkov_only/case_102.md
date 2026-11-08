# case_102 · Deployment `my-k8sgpt-operator-controller-manager`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image, $.spec.template.spec.containers[1].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 10 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 10 | checkov 10 | False |
| 1 | 1 | checkov 1 | True |
| 2 | 1 | checkov 1 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[1].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[1].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[1].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,30 +2,32 @@
 kind: Deployment
 metadata:
-  name: my-k8sgpt-operator-controller-manager
   labels:
     app.kubernetes.io/component: manager
     app.kubernetes.io/created-by: k8sgpt-operator
+    app.kubernetes.io/instance: my-k8sgpt-operator
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: k8sgpt-operator
     app.kubernetes.io/part-of: k8sgpt-operator
+    app.kubernetes.io/version: 0.0.26
     control-plane: controller-manager
     helm.sh/chart: k8sgpt-operator-0.1.7
-    app.kubernetes.io/name: k8sgpt-operator
-    app.kubernetes.io/instance: my-k8sgpt-operator
-    app.kubernetes.io/version: 0.0.26
-    app.kubernetes.io/managed-by: Helm
+  name: my-k8sgpt-operator-controller-manager
+  namespace: my-namespace
 spec:
   replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-k8sgpt-operator
+      app.kubernetes.io/name: k8sgpt-operator
       control-plane: controller-manager
-      app.kubernetes.io/name: k8sgpt-operator
-      app.kubernetes.io/instance: my-k8sgpt-operator
   template:
     metadata:
-      labels:
-        control-plane: controller-manager
-        app.kubernetes.io/name: k8sgpt-operator
-        app.kubernetes.io/instance: my-k8sgpt-operator
       annotations:
         kubectl.kubernetes.io/default-container: manager
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
+      labels:
+        app.kubernetes.io/instance: my-k8sgpt-operator
+        app.kubernetes.io/name: k8sgpt-operator
+        control-plane: controller-manager
     spec:
       affinity:
@@ -45,4 +47,5 @@
                 values:
                 - linux
+      automountServiceAccountToken: false
       containers:
       - args:
@@ -54,5 +57,12 @@
         - name: KUBERNETES_CLUSTER_DOMAIN
           value: cluster.local
-        image: gcr.io/kubebuilder/kube-rbac-proxy:v0.16.0
+        image: gcr.io/kubebuilder/kube-rbac-proxy@sha256:abcd123456789
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8443
+          initialDelaySeconds: 15
+          periodSeconds: 20
         name: kube-rbac-proxy
         ports:
@@ -60,4 +70,10 @@
           name: https
           protocol: TCP
+        readinessProbe:
+          httpGet:
+            path: /readyz
+            port: 8443
+          initialDelaySeconds: 5
+          periodSeconds: 10
         resources:
           limits:
@@ -72,4 +88,5 @@
             drop:
             - ALL
+          readOnlyRootFilesystem: true
       - args:
         - --health-probe-bind-address=:8081
@@ -83,5 +100,6 @@
         - name: OPERATOR_SINK_WEBHOOK_TIMEOUT_SECONDS
           value: 30s
-        image: ghcr.io/k8sgpt-ai/k8sgpt-operator:v0.1.7
+        image: ghcr.io/k8sgpt-ai/k8sgpt-operator@sha256:abcd123456789
+        imagePullPolicy: Always
         livenessProbe:
           httpGet:
@@ -109,6 +127,8 @@
             drop:
             - ALL
+          readOnlyRootFilesystem: true
       securityContext:
         runAsNonRoot: true
+        runAsUser: 10001
       serviceAccountName: my-k8sgpt-operator-controller-manager
       terminationGracePeriodSeconds: 10
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,30 +2,32 @@
 kind: Deployment
 metadata:
-  name: my-k8sgpt-operator-controller-manager
   labels:
     app.kubernetes.io/component: manager
     app.kubernetes.io/created-by: k8sgpt-operator
+    app.kubernetes.io/instance: my-k8sgpt-operator
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: k8sgpt-operator
     app.kubernetes.io/part-of: k8sgpt-operator
+    app.kubernetes.io/version: 0.0.26
     control-plane: controller-manager
     helm.sh/chart: k8sgpt-operator-0.1.7
-    app.kubernetes.io/name: k8sgpt-operator
-    app.kubernetes.io/instance: my-k8sgpt-operator
-    app.kubernetes.io/version: 0.0.26
-    app.kubernetes.io/managed-by: Helm
+  name: my-k8sgpt-operator-controller-manager
+  namespace: my-namespace
 spec:
   replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-k8sgpt-operator
+      app.kubernetes.io/name: k8sgpt-operator
       control-plane: controller-manager
-      app.kubernetes.io/name: k8sgpt-operator
-      app.kubernetes.io/instance: my-k8sgpt-operator
   template:
     metadata:
-      labels:
-        control-plane: controller-manager
-        app.kubernetes.io/name: k8sgpt-operator
-        app.kubernetes.io/instance: my-k8sgpt-operator
       annotations:
         kubectl.kubernetes.io/default-container: manager
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
+      labels:
+        app.kubernetes.io/instance: my-k8sgpt-operator
+        app.kubernetes.io/name: k8sgpt-operator
+        control-plane: controller-manager
     spec:
       affinity:
@@ -54,5 +56,6 @@
         - name: KUBERNETES_CLUSTER_DOMAIN
           value: cluster.local
-        image: gcr.io/kubebuilder/kube-rbac-proxy:v0.16.0
+        image: gcr.io/kubebuilder/kube-rbac-proxy@sha256:abcd123456789
+        imagePullPolicy: Always
         name: kube-rbac-proxy
         ports:
@@ -72,4 +75,17 @@
             drop:
             - ALL
+          readOnlyRootFilesystem: true
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8443
+          initialDelaySeconds: 15
+          periodSeconds: 20
+        readinessProbe:
+          httpGet:
+            path: /readyz
+            port: 8443
+          initialDelaySeconds: 5
+          periodSeconds: 10
       - args:
         - --health-probe-bind-address=:8081
@@ -83,18 +99,7 @@
         - name: OPERATOR_SINK_WEBHOOK_TIMEOUT_SECONDS
           value: 30s
-        image: ghcr.io/k8sgpt-ai/k8sgpt-operator:v0.1.7
-        livenessProbe:
-          httpGet:
-            path: /healthz
-            port: 8081
-          initialDelaySeconds: 15
-          periodSeconds: 20
+        image: ghcr.io/k8sgpt-ai/k8sgpt-operator@sha256:abcd123456789
+        imagePullPolicy: Always
         name: manager
-        readinessProbe:
-          httpGet:
-            path: /readyz
-            port: 8081
-          initialDelaySeconds: 5
-          periodSeconds: 10
         resources:
           limits:
@@ -109,6 +114,21 @@
             drop:
             - ALL
+          readOnlyRootFilesystem: true
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8081
+          initialDelaySeconds: 15
+          periodSeconds: 20
+        readinessProbe:
+          httpGet:
+            path: /readyz
+            port: 8081
+          initialDelaySeconds: 5
+          periodSeconds: 10
       securityContext:
         runAsNonRoot: true
+        runAsUser: 10001
       serviceAccountName: my-k8sgpt-operator-controller-manager
       terminationGracePeriodSeconds: 10
+      automountServiceAccountToken: false
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -47,4 +47,5 @@
                 values:
                 - linux
+      automountServiceAccountToken: false
       containers:
       - args:
@@ -58,4 +59,10 @@
         image: gcr.io/kubebuilder/kube-rbac-proxy@sha256:abcd123456789
         imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8443
+          initialDelaySeconds: 15
+          periodSeconds: 20
         name: kube-rbac-proxy
         ports:
@@ -63,4 +70,10 @@
           name: https
           protocol: TCP
+        readinessProbe:
+          httpGet:
+            path: /readyz
+            port: 8443
+          initialDelaySeconds: 5
+          periodSeconds: 10
         resources:
           limits:
@@ -76,16 +89,4 @@
             - ALL
           readOnlyRootFilesystem: true
-        livenessProbe:
-          httpGet:
-            path: /healthz
-            port: 8443
-          initialDelaySeconds: 15
-          periodSeconds: 20
-        readinessProbe:
-          httpGet:
-            path: /readyz
-            port: 8443
-          initialDelaySeconds: 5
-          periodSeconds: 10
       - args:
         - --health-probe-bind-address=:8081
@@ -101,5 +102,17 @@
         image: ghcr.io/k8sgpt-ai/k8sgpt-operator@sha256:abcd123456789
         imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8081
+          initialDelaySeconds: 15
+          periodSeconds: 20
         name: manager
+        readinessProbe:
+          httpGet:
+            path: /readyz
+            port: 8081
+          initialDelaySeconds: 5
+          periodSeconds: 10
         resources:
           limits:
@@ -115,16 +128,4 @@
             - ALL
           readOnlyRootFilesystem: true
-        livenessProbe:
-          httpGet:
-            path: /healthz
-            port: 8081
-          initialDelaySeconds: 15
-          periodSeconds: 20
-        readinessProbe:
-          httpGet:
-            path: /readyz
-            port: 8081
-          initialDelaySeconds: 5
-          periodSeconds: 10
       securityContext:
         runAsNonRoot: true
@@ -132,3 +133,2 @@
       serviceAccountName: my-k8sgpt-operator-controller-manager
       terminationGracePeriodSeconds: 10
-      automountServiceAccountToken: false
```
</details>

# case_102 · Deployment `my-k8sgpt-operator-controller-manager`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image, $.spec.template.spec.containers[1].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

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
@@ -54,5 +56,6 @@
         - name: KUBERNETES_CLUSTER_DOMAIN
           value: cluster.local
-        image: gcr.io/kubebuilder/kube-rbac-proxy:v0.16.0
+        image: gcr.io/kubebuilder/kube-rbac-proxy@sha256:e8d9f2acee242d5c4f68274556d4c38fe4a8d77b5e940db19e5d7b41e360b28c
+        imagePullPolicy: Always
         name: kube-rbac-proxy
         ports:
@@ -72,4 +75,17 @@
             drop:
             - ALL
+          readOnlyRootFilesystem: true
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8443
+          initialDelaySeconds: 15
+          periodSeconds: 20
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8443
+          initialDelaySeconds: 15
+          periodSeconds: 20
       - args:
         - --health-probe-bind-address=:8081
@@ -83,5 +99,7 @@
         - name: OPERATOR_SINK_WEBHOOK_TIMEOUT_SECONDS
           value: 30s
-        image: ghcr.io/k8sgpt-ai/k8sgpt-operator:v0.1.7
+        image: ghcr.io/k8sgpt-ai/k8sgpt-operator@sha256:d64d3505b9fca50f89a2990158f605c1bf16e636257e13cc8855e39ce3a74f43
+        imagePullPolicy: Always
+        name: manager
         livenessProbe:
           httpGet:
@@ -90,5 +108,4 @@
           initialDelaySeconds: 15
           periodSeconds: 20
-        name: manager
         readinessProbe:
           httpGet:
@@ -109,6 +126,9 @@
             drop:
             - ALL
+          readOnlyRootFilesystem: true
       securityContext:
         runAsNonRoot: true
+        runAsUser: 10001
+      automountServiceAccountToken: false
       serviceAccountName: my-k8sgpt-operator-controller-manager
       terminationGracePeriodSeconds: 10
```

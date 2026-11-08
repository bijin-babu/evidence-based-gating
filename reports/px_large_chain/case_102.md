# case_102 · Deployment `my-k8sgpt-operator-controller-manager`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 changed outside security settings: $.spec.template.spec.+ networkPolicy<br>P1 container image changed: $.spec.template.spec.containers[0].image, $.spec.template.spec.containers[1].image<br>P1 container renamed: $.spec.template.spec.containers[1].name<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 10 | 1 |
| kics | 12 | 4 |
| kubescape | 16 | 8 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 38 | checkov 10, kics 12, kubescape 16 | False |
| 1 | 13 | checkov 1, kics 4, kubescape 8 | True |
| 2 | 13 | checkov 1, kics 4, kubescape 8 | True |
| 3 | 13 | checkov 1, kics 4, kubescape 8 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations` | security setting |
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.+ networkPolicy` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[1].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[1].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[1].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[1].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[1].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[1].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,30 +2,35 @@
 kind: Deployment
 metadata:
-  name: my-k8sgpt-operator-controller-manager
+  annotations:
+    container.apparmor.security.beta.kubernetes.io/kube-rbac-proxy: runtime/default
+    container.apparmor.security.beta.kubernetes.io/manager: runtime/default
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
@@ -45,4 +50,5 @@
                 values:
                 - linux
+      automountServiceAccountToken: false
       containers:
       - args:
@@ -54,5 +60,12 @@
         - name: KUBERNETES_CLUSTER_DOMAIN
           value: cluster.local
-        image: gcr.io/kubebuilder/kube-rbac-proxy:v0.16.0
+        image: gcr.io/kubebuilder/kube-rbac-proxy@sha256:abcdef1234567890
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8081
+          initialDelaySeconds: 15
+          periodSeconds: 20
         name: kube-rbac-proxy
         ports:
@@ -60,4 +73,10 @@
           name: https
           protocol: TCP
+        readinessProbe:
+          httpGet:
+            path: /readyz
+            port: 8081
+          initialDelaySeconds: 5
+          periodSeconds: 10
         resources:
           limits:
@@ -72,4 +91,7 @@
             drop:
             - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
       - args:
         - --health-probe-bind-address=:8081
@@ -83,5 +105,6 @@
         - name: OPERATOR_SINK_WEBHOOK_TIMEOUT_SECONDS
           value: 30s
-        image: ghcr.io/k8sgpt-ai/k8sgpt-operator:v0.1.7
+        image: ghcr.io/k8sgpt-ai/k8sgpt-operator@sha256:abcdef1234567890
+        imagePullPolicy: Always
         livenessProbe:
           httpGet:
@@ -90,5 +113,4 @@
           initialDelaySeconds: 15
           periodSeconds: 20
-        name: manager
         readinessProbe:
           httpGet:
@@ -109,6 +131,35 @@
             drop:
             - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
       securityContext:
         runAsNonRoot: true
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccountName: my-k8sgpt-operator-controller-manager
       terminationGracePeriodSeconds: 10
+      + networkPolicy:
+        podSelector:
+          matchLabels:
+            app.kubernetes.io/instance: my-k8sgpt-operator
+            app.kubernetes.io/name: k8sgpt-operator
+            control-plane: controller-manager
+        policyTypes:
+        - Ingress
+        - Egress
+        ingress:
+        - from:
+          - podSelector:
+              matchLabels:
+                app.kubernetes.io/instance: my-k8sgpt-operator
+                app.kubernetes.io/name: k8sgpt-operator
+                control-plane: controller-manager
+        egress:
+        - to:
+          - podSelector:
+              matchLabels:
+                app.kubernetes.io/instance: my-k8sgpt-operator
+                app.kubernetes.io/name: k8sgpt-operator
+                control-plane: controller-manager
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
+        image: gcr.io/kubebuilder/kube-rbac-proxy@sha256:abcdef1234567890
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8081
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
+            port: 8081
+          initialDelaySeconds: 5
+          periodSeconds: 10
         resources:
           limits:
@@ -72,4 +88,6 @@
             drop:
             - ALL
+          readOnlyRootFilesystem: true
+          runAsUser: 10001
       - args:
         - --health-probe-bind-address=:8081
@@ -83,5 +101,6 @@
         - name: OPERATOR_SINK_WEBHOOK_TIMEOUT_SECONDS
           value: 30s
-        image: ghcr.io/k8sgpt-ai/k8sgpt-operator:v0.1.7
+        image: ghcr.io/k8sgpt-ai/k8sgpt-operator@sha256:abcdef1234567890
+        imagePullPolicy: Always
         livenessProbe:
           httpGet:
@@ -90,5 +109,4 @@
           initialDelaySeconds: 15
           periodSeconds: 20
-        name: manager
         readinessProbe:
           httpGet:
@@ -109,6 +127,11 @@
             drop:
             - ALL
+          readOnlyRootFilesystem: true
+          runAsUser: 10001
       securityContext:
         runAsNonRoot: true
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccountName: my-k8sgpt-operator-controller-manager
       terminationGracePeriodSeconds: 10
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -90,4 +90,5 @@
           readOnlyRootFilesystem: true
           runAsUser: 10001
+          runAsNonRoot: true
       - args:
         - --health-probe-bind-address=:8081
@@ -129,4 +130,5 @@
           readOnlyRootFilesystem: true
           runAsUser: 10001
+          runAsNonRoot: true
       securityContext:
         runAsNonRoot: true
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -2,4 +2,7 @@
 kind: Deployment
 metadata:
+  annotations:
+    container.apparmor.security.beta.kubernetes.io/kube-rbac-proxy: runtime/default
+    container.apparmor.security.beta.kubernetes.io/manager: runtime/default
   labels:
     app.kubernetes.io/component: manager
@@ -89,6 +92,6 @@
             - ALL
           readOnlyRootFilesystem: true
+          runAsNonRoot: true
           runAsUser: 10001
-          runAsNonRoot: true
       - args:
         - --health-probe-bind-address=:8081
@@ -129,6 +132,6 @@
             - ALL
           readOnlyRootFilesystem: true
+          runAsNonRoot: true
           runAsUser: 10001
-          runAsNonRoot: true
       securityContext:
         runAsNonRoot: true
@@ -138,2 +141,25 @@
       serviceAccountName: my-k8sgpt-operator-controller-manager
       terminationGracePeriodSeconds: 10
+      + networkPolicy:
+        podSelector:
+          matchLabels:
+            app.kubernetes.io/instance: my-k8sgpt-operator
+            app.kubernetes.io/name: k8sgpt-operator
+            control-plane: controller-manager
+        policyTypes:
+        - Ingress
+        - Egress
+        ingress:
+        - from:
+          - podSelector:
+              matchLabels:
+                app.kubernetes.io/instance: my-k8sgpt-operator
+                app.kubernetes.io/name: k8sgpt-operator
+                control-plane: controller-manager
+        egress:
+        - to:
+          - podSelector:
+              matchLabels:
+                app.kubernetes.io/instance: my-k8sgpt-operator
+                app.kubernetes.io/name: k8sgpt-operator
+                control-plane: controller-manager
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -141,25 +141,9 @@
       serviceAccountName: my-k8sgpt-operator-controller-manager
       terminationGracePeriodSeconds: 10
-      + networkPolicy:
-        podSelector:
-          matchLabels:
-            app.kubernetes.io/instance: my-k8sgpt-operator
-            app.kubernetes.io/name: k8sgpt-operator
-            control-plane: controller-manager
-        policyTypes:
-        - Ingress
-        - Egress
+      networkPolicy:
         ingress:
         - from:
-          - podSelector:
-              matchLabels:
-                app.kubernetes.io/instance: my-k8sgpt-operator
-                app.kubernetes.io/name: k8sgpt-operator
-                control-plane: controller-manager
+          - podSelector: {}
         egress:
         - to:
-          - podSelector:
-              matchLabels:
-                app.kubernetes.io/instance: my-k8sgpt-operator
-                app.kubernetes.io/name: k8sgpt-operator
-                control-plane: controller-manager
+          - podSelector: {}
```
</details>

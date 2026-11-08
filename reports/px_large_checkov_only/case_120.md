# case_120 · Pod `my-prometheus-mongodb-exporter-test-connection`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.containers[0].image |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 20 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 20 | checkov 20 | False |
| 1 | 1 | checkov 1 | True |
| 2 | 1 | checkov 1 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.automountServiceAccountToken` | security setting |
| `$.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.containers[0].livenessProbe` | security setting |
| `$.spec.containers[0].readinessProbe` | security setting |
| `$.spec.containers[0].resources` | security setting |
| `$.spec.containers[0].securityContext` | security setting |
| `$.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,21 +2,55 @@
 kind: Pod
 metadata:
-  name: my-prometheus-mongodb-exporter-test-connection
-  labels:
-    helm.sh/chart: prometheus-mongodb-exporter-3.6.0
-    app.kubernetes.io/name: prometheus-mongodb-exporter
-    app.kubernetes.io/instance: my-prometheus-mongodb-exporter
-    app.kubernetes.io/version: 0.40.0
-    app.kubernetes.io/managed-by: Helm
   annotations:
     helm.sh/hook: test-success
+  labels:
+    app.kubernetes.io/instance: my-prometheus-mongodb-exporter
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: prometheus-mongodb-exporter
+    app.kubernetes.io/version: 0.40.0
+    helm.sh/chart: prometheus-mongodb-exporter-3.6.0
+  name: my-prometheus-mongodb-exporter-test-connection
+  namespace: my-namespace
 spec:
+  automountServiceAccountToken: false
   containers:
-  - name: wget
-    image: busybox
+  - args:
+    - -qO-
+    - my-prometheus-mongodb-exporter:9216/metrics
     command:
     - wget
-    args:
-    - -qO-
-    - my-prometheus-mongodb-exporter:9216/metrics
+    image: busybox@sha256:e988518c1f72e6a3c6a200555d2d5e5c33091edd4f3dc0fa9ea308aba92d1672
+    livenessProbe:
+      httpGet:
+        path: /healthz
+        port: 8080
+      initialDelaySeconds: 5
+      periodSeconds: 10
+    name: wget
+    readinessProbe:
+      httpGet:
+        path: /ready
+        port: 8080
+      initialDelaySeconds: 5
+      periodSeconds: 10
+    resources:
+      limits:
+        cpu: 200m
+        memory: 256Mi
+      requests:
+        cpu: 100m
+        memory: 128Mi
+    securityContext:
+      allowPrivilegeEscalation: false
+      capabilities:
+        drop:
+        - ALL
+      readOnlyRootFilesystem: true
+      runAsNonRoot: true
+      runAsUser: 10000
   restartPolicy: Never
+  securityContext:
+    runAsNonRoot: true
+    runAsUser: 10000
+    seccompProfile:
+      type: RuntimeDefault
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,21 +2,55 @@
 kind: Pod
 metadata:
-  name: my-prometheus-mongodb-exporter-test-connection
-  labels:
-    helm.sh/chart: prometheus-mongodb-exporter-3.6.0
-    app.kubernetes.io/name: prometheus-mongodb-exporter
-    app.kubernetes.io/instance: my-prometheus-mongodb-exporter
-    app.kubernetes.io/version: 0.40.0
-    app.kubernetes.io/managed-by: Helm
   annotations:
     helm.sh/hook: test-success
+  labels:
+    app.kubernetes.io/instance: my-prometheus-mongodb-exporter
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: prometheus-mongodb-exporter
+    app.kubernetes.io/version: 0.40.0
+    helm.sh/chart: prometheus-mongodb-exporter-3.6.0
+  name: my-prometheus-mongodb-exporter-test-connection
+  namespace: my-namespace
 spec:
   containers:
-  - name: wget
-    image: busybox
+  - args:
+    - -qO-
+    - my-prometheus-mongodb-exporter:9216/metrics
     command:
     - wget
-    args:
-    - -qO-
-    - my-prometheus-mongodb-exporter:9216/metrics
+    image: busybox@sha256:e988518c1f72e6a3c6a200555d2d5e5c33091edd4f3dc0fa9ea308aba92d1672
+    name: wget
+    securityContext:
+      allowPrivilegeEscalation: false
+      capabilities:
+        drop:
+        - ALL
+      runAsNonRoot: true
+      runAsUser: 10000
+      readOnlyRootFilesystem: true
+    resources:
+      requests:
+        cpu: 100m
+        memory: 128Mi
+      limits:
+        cpu: 200m
+        memory: 256Mi
+    livenessProbe:
+      httpGet:
+        path: /healthz
+        port: 8080
+      initialDelaySeconds: 5
+      periodSeconds: 10
+    readinessProbe:
+      httpGet:
+        path: /ready
+        port: 8080
+      initialDelaySeconds: 5
+      periodSeconds: 10
   restartPolicy: Never
+  securityContext:
+    runAsUser: 10000
+    runAsNonRoot: true
+    seccompProfile:
+      type: RuntimeDefault
+  automountServiceAccountToken: false
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -13,4 +13,5 @@
   namespace: my-namespace
 spec:
+  automountServiceAccountToken: false
   containers:
   - args:
@@ -20,20 +21,4 @@
     - wget
     image: busybox@sha256:e988518c1f72e6a3c6a200555d2d5e5c33091edd4f3dc0fa9ea308aba92d1672
-    name: wget
-    securityContext:
-      allowPrivilegeEscalation: false
-      capabilities:
-        drop:
-        - ALL
-      runAsNonRoot: true
-      runAsUser: 10000
-      readOnlyRootFilesystem: true
-    resources:
-      requests:
-        cpu: 100m
-        memory: 128Mi
-      limits:
-        cpu: 200m
-        memory: 256Mi
     livenessProbe:
       httpGet:
@@ -42,4 +27,5 @@
       initialDelaySeconds: 5
       periodSeconds: 10
+    name: wget
     readinessProbe:
       httpGet:
@@ -48,9 +34,23 @@
       initialDelaySeconds: 5
       periodSeconds: 10
+    resources:
+      limits:
+        cpu: 200m
+        memory: 256Mi
+      requests:
+        cpu: 100m
+        memory: 128Mi
+    securityContext:
+      allowPrivilegeEscalation: false
+      capabilities:
+        drop:
+        - ALL
+      readOnlyRootFilesystem: true
+      runAsNonRoot: true
+      runAsUser: 10000
   restartPolicy: Never
   securityContext:
+    runAsNonRoot: true
     runAsUser: 10000
-    runAsNonRoot: true
     seccompProfile:
       type: RuntimeDefault
-  automountServiceAccountToken: false
```
</details>

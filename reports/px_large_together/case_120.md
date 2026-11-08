# case_120 · Pod `my-prometheus-mongodb-exporter-test-connection`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.containers[0].image<br>P1 serviceAccountName changed: $.spec.serviceAccountName |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 20 | 1 |
| kics | 22 | 4 |
| kubescape | 24 | 8 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 66 | checkov 20, kics 22, kubescape 24 | False |
| 1 | 20 | checkov 3, kics 7, kubescape 10 | True |
| 2 | 13 | checkov 1, kics 4, kubescape 8 | True |
| 3 | 13 | checkov 1, kics 4, kubescape 8 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.automountServiceAccountToken` | security setting |
| `$.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.containers[0].livenessProbe` | security setting |
| `$.spec.containers[0].readinessProbe` | security setting |
| `$.spec.containers[0].resources` | security setting |
| `$.spec.containers[0].securityContext` | security setting |
| `$.spec.securityContext` | security setting |
| `$.spec.serviceAccountName` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,21 +2,57 @@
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
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
+  labels:
+    app.kubernetes.io/instance: my-prometheus-mongodb-exporter
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: prometheus-mongodb-exporter
+    app.kubernetes.io/version: 0.40.0
+    helm.sh/chart: prometheus-mongodb-exporter-3.6.0
+  name: my-prometheus-mongodb-exporter-test-connection
+  namespace: custom-namespace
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
+    image: busybox@sha256:e9fe3964ef983e26807b171eb802b22f8a1fdc906b22f0fca29553d30e5e300a
+    livenessProbe:
+      httpGet:
+        path: /metrics
+        port: 9216
+      initialDelaySeconds: 5
+      periodSeconds: 10
+    name: wget
+    readinessProbe:
+      httpGet:
+        path: /metrics
+        port: 9216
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
+      seccompProfile:
+        type: RuntimeDefault
   restartPolicy: Never
+  securityContext:
+    runAsNonRoot: true
+    runAsUser: 10000
+  serviceAccountName: default
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,21 +2,53 @@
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
+  namespace: custom-namespace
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
+    image: busybox@sha256:e9fe3964ef983e26807b171eb802b22f8a1fdc906b22f0fca29553d30e5e300a
+    name: wget
+    securityContext:
+      runAsNonRoot: true
+      runAsUser: 1000
+      allowPrivilegeEscalation: false
+      readOnlyRootFilesystem: true
+      capabilities:
+        drop:
+        - ALL
+    resources:
+      requests:
+        cpu: 100m
+        memory: 128Mi
+      limits:
+        cpu: 200m
+        memory: 256Mi
+    readinessProbe:
+      httpGet:
+        path: /metrics
+        port: 9216
+      initialDelaySeconds: 5
+      periodSeconds: 10
+    livenessProbe:
+      httpGet:
+        path: /metrics
+        port: 9216
+      initialDelaySeconds: 5
+      periodSeconds: 10
+  securityContext:
+    runAsNonRoot: true
+    runAsUser: 1000
+  automountServiceAccountToken: false
   restartPolicy: Never
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -4,4 +4,5 @@
   annotations:
     helm.sh/hook: test-success
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
   labels:
     app.kubernetes.io/instance: my-prometheus-mongodb-exporter
@@ -13,4 +14,5 @@
   namespace: custom-namespace
 spec:
+  automountServiceAccountToken: false
   containers:
   - args:
@@ -20,20 +22,11 @@
     - wget
     image: busybox@sha256:e9fe3964ef983e26807b171eb802b22f8a1fdc906b22f0fca29553d30e5e300a
+    livenessProbe:
+      httpGet:
+        path: /metrics
+        port: 9216
+      initialDelaySeconds: 5
+      periodSeconds: 10
     name: wget
-    securityContext:
-      runAsNonRoot: true
-      runAsUser: 1000
-      allowPrivilegeEscalation: false
-      readOnlyRootFilesystem: true
-      capabilities:
-        drop:
-        - ALL
-    resources:
-      requests:
-        cpu: 100m
-        memory: 128Mi
-      limits:
-        cpu: 200m
-        memory: 256Mi
     readinessProbe:
       httpGet:
@@ -42,13 +35,24 @@
       initialDelaySeconds: 5
       periodSeconds: 10
-    livenessProbe:
-      httpGet:
-        path: /metrics
-        port: 9216
-      initialDelaySeconds: 5
-      periodSeconds: 10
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
+      seccompProfile:
+        type: RuntimeDefault
+  restartPolicy: Never
   securityContext:
     runAsNonRoot: true
-    runAsUser: 1000
-  automountServiceAccountToken: false
-  restartPolicy: Never
+    runAsUser: 10000
+  serviceAccountName: default
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>

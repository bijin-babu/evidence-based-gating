# case_077 · Job `my-mimir-distributed-smoke-test`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 14 | 1 |
| kics | 17 | 4 |
| kubescape | 21 | 9 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 52 | checkov 14, kics 17, kubescape 21 | False |
| 1 | 14 | checkov 1, kics 4, kubescape 9 | True |
| 2 | 14 | checkov 1, kics 4, kubescape 9 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,15 +2,15 @@
 kind: Job
 metadata:
-  name: my-mimir-distributed-smoke-test
-  labels:
-    helm.sh/chart: mimir-distributed-5.4.1
-    app.kubernetes.io/name: mimir
-    app.kubernetes.io/instance: my-mimir-distributed
-    app.kubernetes.io/component: smoke-test
-    app.kubernetes.io/version: 2.13.0
-    app.kubernetes.io/managed-by: Helm
   annotations:
     helm.sh/hook: test
-  namespace: default
+  labels:
+    app.kubernetes.io/component: smoke-test
+    app.kubernetes.io/instance: my-mimir-distributed
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: mimir
+    app.kubernetes.io/version: 2.13.0
+    helm.sh/chart: mimir-distributed-5.4.1
+  name: my-mimir-distributed-smoke-test
+  namespace: non-default-namespace
 spec:
   backoffLimit: 5
@@ -21,25 +21,14 @@
     metadata:
       labels:
+        app.kubernetes.io/component: smoke-test
+        app.kubernetes.io/instance: my-mimir-distributed
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: mimir
+        app.kubernetes.io/version: 2.13.0
         helm.sh/chart: mimir-distributed-5.4.1
-        app.kubernetes.io/name: mimir
-        app.kubernetes.io/instance: my-mimir-distributed
-        app.kubernetes.io/version: 2.13.0
-        app.kubernetes.io/managed-by: Helm
-        app.kubernetes.io/component: smoke-test
     spec:
-      serviceAccountName: my-mimir-distributed
-      securityContext:
-        fsGroup: 10001
-        runAsGroup: 10001
-        runAsNonRoot: true
-        runAsUser: 10001
-        seccompProfile:
-          type: RuntimeDefault
-      initContainers: []
+      automountServiceAccountToken: false
       containers:
-      - name: smoke-test
-        image: grafana/mimir:2.13.0
-        imagePullPolicy: IfNotPresent
-        args:
+      - args:
         - -target=continuous-test
         - -activity-tracker.filepath=
@@ -51,5 +40,30 @@
         - -tests.write-read-series-test.max-query-age=48h
         - -server.http-listen-port=8080
+        image: grafana/mimir@sha256:<image-digest>
+        imagePullPolicy: Always
+        name: smoke-test
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsGroup: 10001
+          runAsNonRoot: true
+          runAsUser: 10001
+          seccompProfile:
+            type: RuntimeDefault
         volumeMounts: null
+      initContainers: []
       restartPolicy: OnFailure
+      securityContext:
+        fsGroup: 10001
+      serviceAccountName: my-mimir-distributed
       volumes: null
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,15 +2,15 @@
 kind: Job
 metadata:
-  name: my-mimir-distributed-smoke-test
-  labels:
-    helm.sh/chart: mimir-distributed-5.4.1
-    app.kubernetes.io/name: mimir
-    app.kubernetes.io/instance: my-mimir-distributed
-    app.kubernetes.io/component: smoke-test
-    app.kubernetes.io/version: 2.13.0
-    app.kubernetes.io/managed-by: Helm
   annotations:
     helm.sh/hook: test
-  namespace: default
+  labels:
+    app.kubernetes.io/component: smoke-test
+    app.kubernetes.io/instance: my-mimir-distributed
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: mimir
+    app.kubernetes.io/version: 2.13.0
+    helm.sh/chart: mimir-distributed-5.4.1
+  name: my-mimir-distributed-smoke-test
+  namespace: non-default-namespace
 spec:
   backoffLimit: 5
@@ -21,25 +21,13 @@
     metadata:
       labels:
+        app.kubernetes.io/component: smoke-test
+        app.kubernetes.io/instance: my-mimir-distributed
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: mimir
+        app.kubernetes.io/version: 2.13.0
         helm.sh/chart: mimir-distributed-5.4.1
-        app.kubernetes.io/name: mimir
-        app.kubernetes.io/instance: my-mimir-distributed
-        app.kubernetes.io/version: 2.13.0
-        app.kubernetes.io/managed-by: Helm
-        app.kubernetes.io/component: smoke-test
     spec:
-      serviceAccountName: my-mimir-distributed
-      securityContext:
-        fsGroup: 10001
-        runAsGroup: 10001
-        runAsNonRoot: true
-        runAsUser: 10001
-        seccompProfile:
-          type: RuntimeDefault
-      initContainers: []
       containers:
-      - name: smoke-test
-        image: grafana/mimir:2.13.0
-        imagePullPolicy: IfNotPresent
-        args:
+      - args:
         - -target=continuous-test
         - -activity-tracker.filepath=
@@ -51,5 +39,31 @@
         - -tests.write-read-series-test.max-query-age=48h
         - -server.http-listen-port=8080
+        image: grafana/mimir@sha256:<image-digest>
+        imagePullPolicy: Always
+        name: smoke-test
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsGroup: 10001
+          runAsNonRoot: true
+          runAsUser: 10001
+          seccompProfile:
+            type: RuntimeDefault
         volumeMounts: null
+      initContainers: []
       restartPolicy: OnFailure
+      securityContext:
+        fsGroup: 10001
+      serviceAccountName: my-mimir-distributed
+      automountServiceAccountToken: false
       volumes: null
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -28,4 +28,5 @@
         helm.sh/chart: mimir-distributed-5.4.1
     spec:
+      automountServiceAccountToken: false
       containers:
       - args:
@@ -66,4 +67,3 @@
         fsGroup: 10001
       serviceAccountName: my-mimir-distributed
-      automountServiceAccountToken: false
       volumes: null
```
</details>

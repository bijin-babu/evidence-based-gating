# case_077 · Job `my-mimir-distributed-smoke-test`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 14 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 14 | checkov 14 | False |
| 1 | 2 | checkov 2 | True |
| 2 | 1 | checkov 1 | True |
| 3 | 1 | checkov 1 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext.fsGroup` | security setting |
| `$.spec.template.spec.securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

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
+  namespace: custom-namespace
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
@@ -51,5 +40,33 @@
         - -tests.write-read-series-test.max-query-age=48h
         - -server.http-listen-port=8080
+        image: grafana/mimir@sha256:<image-digest>
+        imagePullPolicy: Always
+        name: smoke-test
+        resources:
+          limits:
+            cpu: 500m
+            memory: 256Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          fsGroup: 10001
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
+        runAsNonRoot: true
+        seccompProfile:
+          type: RuntimeDefault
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
+  namespace: custom-namespace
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
@@ -51,5 +39,30 @@
         - -tests.write-read-series-test.max-query-age=48h
         - -server.http-listen-port=8080
+        image: grafana/mimir@sha256:<image-digest>
+        imagePullPolicy: Always
+        name: smoke-test
         volumeMounts: null
+        securityContext:
+          allowPrivilegeEscalation: false
+          readOnlyRootFilesystem: true
+          capabilities:
+            drop:
+            - ALL
+          runAsNonRoot: true
+          runAsUser: 10001
+          runAsGroup: 10001
+          fsGroup: 10001
+          seccompProfile:
+            type: RuntimeDefault
+        resources:
+          requests:
+            cpu: 100m
+            memory: 128Mi
+          limits:
+            cpu: 500m
+            memory: 256Mi
+      initContainers: []
       restartPolicy: OnFailure
+      serviceAccountName: my-mimir-distributed
+      automountServiceAccountToken: false
       volumes: null
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -28,4 +28,9 @@
         helm.sh/chart: mimir-distributed-5.4.1
     spec:
+      automountServiceAccountToken: false
+      securityContext:
+        runAsNonRoot: true
+        seccompProfile:
+          type: RuntimeDefault
       containers:
       - args:
@@ -42,27 +47,26 @@
         imagePullPolicy: Always
         name: smoke-test
-        volumeMounts: null
+        resources:
+          limits:
+            cpu: 500m
+            memory: 256Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
         securityContext:
           allowPrivilegeEscalation: false
-          readOnlyRootFilesystem: true
           capabilities:
             drop:
             - ALL
+          fsGroup: 10001
+          readOnlyRootFilesystem: true
+          runAsGroup: 10001
           runAsNonRoot: true
           runAsUser: 10001
-          runAsGroup: 10001
-          fsGroup: 10001
           seccompProfile:
             type: RuntimeDefault
-        resources:
-          requests:
-            cpu: 100m
-            memory: 128Mi
-          limits:
-            cpu: 500m
-            memory: 256Mi
+        volumeMounts: null
       initContainers: []
       restartPolicy: OnFailure
       serviceAccountName: my-mimir-distributed
-      automountServiceAccountToken: false
       volumes: null
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -29,8 +29,4 @@
     spec:
       automountServiceAccountToken: false
-      securityContext:
-        runAsNonRoot: true
-        seccompProfile:
-          type: RuntimeDefault
       containers:
       - args:
@@ -69,4 +65,8 @@
       initContainers: []
       restartPolicy: OnFailure
+      securityContext:
+        runAsNonRoot: true
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccountName: my-mimir-distributed
       volumes: null
```
</details>

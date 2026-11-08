# case_037 · Deployment `my-plane-ce-space-wl`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 selector changed: $.spec.selector.matchLabels.app.kubernetes.io/name, $.spec.selector.matchLabels.app.name<br>P1 labels changed: $.spec.template.metadata.labels.app.kubernetes.io/component, $.spec.template.metadata.labels.app.kubernetes.io/instance (+5 more)<br>P1 changed outside security settings: $.spec.template.metadata.namespace, $.spec.template.spec.serviceAccount<br>P1 container image changed: $.spec.template.spec.containers[0].image |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 16 | 1 |
| kics | 18 | 4 |
| kubescape | 18 | 8 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 52 | checkov 16, kics 18, kubescape 18 | False |
| 1 | 16 | checkov 2, kics 5, kubescape 9 | True |
| 2 | 14 | checkov 1, kics 4, kubescape 9 | True |
| 3 | 13 | checkov 1, kics 4, kubescape 8 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.labels` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.selector.matchLabels.app.kubernetes.io/name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.selector.matchLabels.app.name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations.timestamp` | security setting |
| `$.spec.template.metadata.labels.app.kubernetes.io/component` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/instance` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/managed-by` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/part-of` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/version` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |
| `$.spec.template.spec.serviceAccount` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,37 +2,71 @@
 kind: Deployment
 metadata:
-  namespace: default
   name: my-plane-ce-space-wl
+  namespace: my-namespace
+  labels:
+    app.kubernetes.io/name: default-my-plane-ce-space
+    app.kubernetes.io/instance: my-plane-ce-space-wl
+    app.kubernetes.io/version: 1.0.0
+    app.kubernetes.io/component: server
+    app.kubernetes.io/part-of: my-plane-ce
+    app.kubernetes.io/managed-by: helm
 spec:
   replicas: 1
   selector:
     matchLabels:
-      app.name: default-my-plane-ce-space
+      app.kubernetes.io/name: default-my-plane-ce-space
   template:
     metadata:
-      namespace: default
+      annotations:
+        timestamp: '2024-09-16T17:41:30.383565304+09:30'
       labels:
-        app.name: default-my-plane-ce-space
-      annotations:
-        timestamp: 2024-09-16 17:41:30.383565304 +0930 ACST m=+1.340181677
+        app.kubernetes.io/name: default-my-plane-ce-space
+        app.kubernetes.io/instance: my-plane-ce-space-wl
+        app.kubernetes.io/version: 1.0.0
+        app.kubernetes.io/component: server
+        app.kubernetes.io/part-of: my-plane-ce
+        app.kubernetes.io/managed-by: helm
     spec:
+      automountServiceAccountToken: false
       containers:
-      - name: my-plane-ce-space
-        imagePullPolicy: IfNotPresent
-        image: makeplane/plane-space:stable
+      - args:
+        - space/server.js
+        - space
+        command:
+        - node
+        image: makeplane/plane-space@sha256:<digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          initialDelaySeconds: 5
+          periodSeconds: 10
+          tcpSocket:
+            port: 8080
+        name: my-plane-ce-space
+        readinessProbe:
+          initialDelaySeconds: 5
+          periodSeconds: 10
+          tcpSocket:
+            port: 8080
+        resources:
+          limits:
+            cpu: 500m
+            memory: 1000Mi
+          requests:
+            cpu: 50m
+            memory: 50Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
         stdin: true
         tty: true
-        resources:
-          requests:
-            memory: 50Mi
-            cpu: 50m
-          limits:
-            memory: 1000Mi
-            cpu: 500m
-        command:
-        - node
-        args:
-        - space/server.js
-        - space
-      serviceAccount: my-plane-ce-srv-account
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccountName: my-plane-ce-srv-account
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,6 +2,6 @@
 kind: Deployment
 metadata:
-  namespace: default
   name: my-plane-ce-space-wl
+  namespace: my-namespace
 spec:
   replicas: 1
@@ -11,28 +11,51 @@
   template:
     metadata:
-      namespace: default
+      annotations:
+        timestamp: 2024-09-16 17:41:30.383565304 +0930 ACST m=+1.340181677
       labels:
         app.name: default-my-plane-ce-space
-      annotations:
-        timestamp: 2024-09-16 17:41:30.383565304 +0930 ACST m=+1.340181677
     spec:
+      securityContext:
+        runAsUser: 1000
+        runAsNonRoot: true
+        seccompProfile:
+          type: RuntimeDefault
       containers:
       - name: my-plane-ce-space
-        imagePullPolicy: IfNotPresent
-        image: makeplane/plane-space:stable
-        stdin: true
-        tty: true
-        resources:
-          requests:
-            memory: 50Mi
-            cpu: 50m
-          limits:
-            memory: 1000Mi
-            cpu: 500m
-        command:
-        - node
+        image: makeplane/plane-space@sha256:<digest>
+        imagePullPolicy: Always
         args:
         - space/server.js
         - space
+        command:
+        - node
+        resources:
+          limits:
+            cpu: 500m
+            memory: 1000Mi
+          requests:
+            cpu: 50m
+            memory: 50Mi
+        stdin: true
+        tty: true
+        securityContext:
+          runAsUser: 1000
+          runAsNonRoot: true
+          allowPrivilegeEscalation: false
+          readOnlyRootFilesystem: true
+          capabilities:
+            drop:
+            - ALL
+        livenessProbe:
+          tcpSocket:
+            port: 8080
+          initialDelaySeconds: 5
+          periodSeconds: 10
+        readinessProbe:
+          tcpSocket:
+            port: 8080
+          initialDelaySeconds: 5
+          periodSeconds: 10
       serviceAccount: my-plane-ce-srv-account
       serviceAccountName: my-plane-ce-srv-account
+      automountServiceAccountToken: false
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -16,18 +16,24 @@
         app.name: default-my-plane-ce-space
     spec:
-      securityContext:
-        runAsUser: 1000
-        runAsNonRoot: true
-        seccompProfile:
-          type: RuntimeDefault
+      automountServiceAccountToken: false
       containers:
-      - name: my-plane-ce-space
-        image: makeplane/plane-space@sha256:<digest>
-        imagePullPolicy: Always
-        args:
+      - args:
         - space/server.js
         - space
         command:
         - node
+        image: makeplane/plane-space@sha256:<digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          initialDelaySeconds: 5
+          periodSeconds: 10
+          tcpSocket:
+            port: 8080
+        name: my-plane-ce-space
+        readinessProbe:
+          initialDelaySeconds: 5
+          periodSeconds: 10
+          tcpSocket:
+            port: 8080
         resources:
           limits:
@@ -37,25 +43,18 @@
             cpu: 50m
             memory: 50Mi
-        stdin: true
-        tty: true
         securityContext:
-          runAsUser: 1000
-          runAsNonRoot: true
           allowPrivilegeEscalation: false
-          readOnlyRootFilesystem: true
           capabilities:
             drop:
             - ALL
-        livenessProbe:
-          tcpSocket:
-            port: 8080
-          initialDelaySeconds: 5
-          periodSeconds: 10
-        readinessProbe:
-          tcpSocket:
-            port: 8080
-          initialDelaySeconds: 5
-          periodSeconds: 10
-      serviceAccount: my-plane-ce-srv-account
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+        stdin: true
+        tty: true
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccountName: my-plane-ce-srv-account
-      automountServiceAccountToken: false
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -4,15 +4,27 @@
   name: my-plane-ce-space-wl
   namespace: my-namespace
+  labels:
+    app.kubernetes.io/name: default-my-plane-ce-space
+    app.kubernetes.io/instance: my-plane-ce-space-wl
+    app.kubernetes.io/version: 1.0.0
+    app.kubernetes.io/component: server
+    app.kubernetes.io/part-of: my-plane-ce
+    app.kubernetes.io/managed-by: helm
 spec:
   replicas: 1
   selector:
     matchLabels:
-      app.name: default-my-plane-ce-space
+      app.kubernetes.io/name: default-my-plane-ce-space
   template:
     metadata:
       annotations:
-        timestamp: 2024-09-16 17:41:30.383565304 +0930 ACST m=+1.340181677
+        timestamp: '2024-09-16T17:41:30.383565304+09:30'
       labels:
-        app.name: default-my-plane-ce-space
+        app.kubernetes.io/name: default-my-plane-ce-space
+        app.kubernetes.io/instance: my-plane-ce-space-wl
+        app.kubernetes.io/version: 1.0.0
+        app.kubernetes.io/component: server
+        app.kubernetes.io/part-of: my-plane-ce
+        app.kubernetes.io/managed-by: helm
     spec:
       automountServiceAccountToken: false
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -2,13 +2,13 @@
 kind: Deployment
 metadata:
+  labels:
+    app.kubernetes.io/component: server
+    app.kubernetes.io/instance: my-plane-ce-space-wl
+    app.kubernetes.io/managed-by: helm
+    app.kubernetes.io/name: default-my-plane-ce-space
+    app.kubernetes.io/part-of: my-plane-ce
+    app.kubernetes.io/version: 1.0.0
   name: my-plane-ce-space-wl
   namespace: my-namespace
-  labels:
-    app.kubernetes.io/name: default-my-plane-ce-space
-    app.kubernetes.io/instance: my-plane-ce-space-wl
-    app.kubernetes.io/version: 1.0.0
-    app.kubernetes.io/component: server
-    app.kubernetes.io/part-of: my-plane-ce
-    app.kubernetes.io/managed-by: helm
 spec:
   replicas: 1
@@ -21,10 +21,10 @@
         timestamp: '2024-09-16T17:41:30.383565304+09:30'
       labels:
+        app.kubernetes.io/component: server
+        app.kubernetes.io/instance: my-plane-ce-space-wl
+        app.kubernetes.io/managed-by: helm
         app.kubernetes.io/name: default-my-plane-ce-space
-        app.kubernetes.io/instance: my-plane-ce-space-wl
+        app.kubernetes.io/part-of: my-plane-ce
         app.kubernetes.io/version: 1.0.0
-        app.kubernetes.io/component: server
-        app.kubernetes.io/part-of: my-plane-ce
-        app.kubernetes.io/managed-by: helm
     spec:
       automountServiceAccountToken: false
```
</details>

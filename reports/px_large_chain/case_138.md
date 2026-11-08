# case_138 · Deployment `my-plane-ce-admin-wl`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 selector changed: $.spec.selector.matchLabels.app.kubernetes.io/instance, $.spec.selector.matchLabels.app.kubernetes.io/name (+1 more)<br>P1 labels changed: $.spec.template.metadata.labels.app.kubernetes.io/instance, $.spec.template.metadata.labels.app.kubernetes.io/managed-by (+3 more)<br>P1 changed outside security settings: $.spec.template.metadata.namespace, $.spec.template.spec.containers[0].stdin (+2 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 16 | 1 |
| kics | 18 | 3 |
| kubescape | 18 | 8 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 52 | checkov 16, kics 18, kubescape 18 | False |
| 1 | 13 | checkov 1, kics 4, kubescape 8 | True |
| 2 | 12 | checkov 1, kics 3, kubescape 8 | True |
| 3 | 12 | checkov 1, kics 3, kubescape 8 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations` | security setting |
| `$.metadata.labels` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.selector.matchLabels.app.kubernetes.io/instance` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.selector.matchLabels.app.kubernetes.io/name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.selector.matchLabels.app.name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations.container.apparmor.security.beta.kubernetes.io/my-plane-ce-admin` | security setting |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.metadata.annotations.timestamp` | security setting |
| `$.spec.template.metadata.labels.app.kubernetes.io/instance` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/managed-by` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/version` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.containers[0].stdin` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].tty` | ⚠️ **not a security setting – blocks gate v2** |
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
+  annotations:
+    container.apparmor.security.beta.kubernetes.io/my-plane-ce-admin: runtime/default
+  labels:
+    app.kubernetes.io/instance: my-plane-ce-admin-wl
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: my-plane-ce-admin
+    app.kubernetes.io/version: 1.0.0
   name: my-plane-ce-admin-wl
+  namespace: my-custom-namespace
 spec:
   replicas: 1
   selector:
     matchLabels:
-      app.name: default-my-plane-ce-admin
+      app.kubernetes.io/instance: my-plane-ce-admin-wl
+      app.kubernetes.io/name: my-plane-ce-admin
   template:
     metadata:
-      namespace: default
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/my-plane-ce-admin: runtime/default
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
-        app.name: default-my-plane-ce-admin
-      annotations:
-        timestamp: 2024-09-16 17:41:30.383650233 +0930 ACST m=+1.340266606
+        app.kubernetes.io/instance: my-plane-ce-admin-wl
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: my-plane-ce-admin
+        app.kubernetes.io/version: 1.0.0
     spec:
+      automountServiceAccountToken: false
       containers:
-      - name: my-plane-ce-admin
-        imagePullPolicy: IfNotPresent
-        image: makeplane/plane-admin:stable
-        stdin: true
-        tty: true
-        resources:
-          requests:
-            memory: 50Mi
-            cpu: 50m
-          limits:
-            memory: 1000Mi
-            cpu: 500m
+      - args:
+        - admin/server.js
+        - admin
         command:
         - node
-        args:
-        - admin/server.js
-        - admin
-      serviceAccount: my-plane-ce-srv-account
+        image: makeplane/plane-admin@sha256:<image-digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 3
+          periodSeconds: 3
+        name: my-plane-ce-admin
+        readinessProbe:
+          httpGet:
+            path: /ready
+            port: 8080
+          initialDelaySeconds: 3
+          periodSeconds: 3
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
@@ -2,37 +2,71 @@
 kind: Deployment
 metadata:
-  namespace: default
   name: my-plane-ce-admin-wl
+  namespace: my-custom-namespace
+  labels:
+    app.kubernetes.io/name: my-plane-ce-admin
+    app.kubernetes.io/instance: my-plane-ce-admin-wl
+    app.kubernetes.io/version: 1.0.0
+    app.kubernetes.io/managed-by: Helm
 spec:
   replicas: 1
   selector:
     matchLabels:
-      app.name: default-my-plane-ce-admin
+      app.kubernetes.io/name: my-plane-ce-admin
+      app.kubernetes.io/instance: my-plane-ce-admin-wl
   template:
     metadata:
-      namespace: default
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
+        timestamp: 2024-09-16 17:41:30.383650233 +0930 ACST m=+1.340266606
       labels:
-        app.name: default-my-plane-ce-admin
-      annotations:
-        timestamp: 2024-09-16 17:41:30.383650233 +0930 ACST m=+1.340266606
+        app.kubernetes.io/name: my-plane-ce-admin
+        app.kubernetes.io/instance: my-plane-ce-admin-wl
+        app.kubernetes.io/version: 1.0.0
+        app.kubernetes.io/managed-by: Helm
     spec:
+      automountServiceAccountToken: false
       containers:
-      - name: my-plane-ce-admin
-        imagePullPolicy: IfNotPresent
-        image: makeplane/plane-admin:stable
+      - args:
+        - admin/server.js
+        - admin
+        command:
+        - node
+        image: makeplane/plane-admin@sha256:<image-digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 3
+          periodSeconds: 3
+        name: my-plane-ce-admin
+        readinessProbe:
+          httpGet:
+            path: /ready
+            port: 8080
+          initialDelaySeconds: 3
+          periodSeconds: 3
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
-        - admin/server.js
-        - admin
-      serviceAccount: my-plane-ce-srv-account
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccountName: my-plane-ce-srv-account
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -2,27 +2,29 @@
 kind: Deployment
 metadata:
+  annotations:
+    container.apparmor.security.beta.kubernetes.io/my-plane-ce-admin: runtime/default
+  labels:
+    app.kubernetes.io/instance: my-plane-ce-admin-wl
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: my-plane-ce-admin
+    app.kubernetes.io/version: 1.0.0
   name: my-plane-ce-admin-wl
   namespace: my-custom-namespace
-  labels:
-    app.kubernetes.io/name: my-plane-ce-admin
-    app.kubernetes.io/instance: my-plane-ce-admin-wl
-    app.kubernetes.io/version: 1.0.0
-    app.kubernetes.io/managed-by: Helm
 spec:
   replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-plane-ce-admin-wl
       app.kubernetes.io/name: my-plane-ce-admin
-      app.kubernetes.io/instance: my-plane-ce-admin-wl
   template:
     metadata:
       annotations:
+        container.apparmor.security.beta.kubernetes.io/my-plane-ce-admin: runtime/default
         seccomp.security.alpha.kubernetes.io/pod: runtime/default
-        timestamp: 2024-09-16 17:41:30.383650233 +0930 ACST m=+1.340266606
       labels:
+        app.kubernetes.io/instance: my-plane-ce-admin-wl
+        app.kubernetes.io/managed-by: Helm
         app.kubernetes.io/name: my-plane-ce-admin
-        app.kubernetes.io/instance: my-plane-ce-admin-wl
         app.kubernetes.io/version: 1.0.0
-        app.kubernetes.io/managed-by: Helm
     spec:
       automountServiceAccountToken: false
@@ -63,6 +65,4 @@
           runAsNonRoot: true
           runAsUser: 10000
-        stdin: true
-        tty: true
       securityContext:
         runAsNonRoot: true
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>

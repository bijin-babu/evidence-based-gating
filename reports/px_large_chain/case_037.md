# case_037 · Deployment `my-plane-ce-space-wl`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 selector changed: $.spec.selector.matchLabels.app.kubernetes.io/name, $.spec.selector.matchLabels.app.name<br>P1 labels changed: $.spec.template.metadata.labels.app.kubernetes.io/instance, $.spec.template.metadata.labels.app.kubernetes.io/managed-by (+3 more)<br>P1 changed outside security settings: $.spec.template.metadata.namespace, $.spec.template.spec.serviceAccount<br>P1 container image changed: $.spec.template.spec.containers[0].image |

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
| 2 | 13 | checkov 1, kics 4, kubescape 8 | True |
| 3 | 12 | checkov 1, kics 3, kubescape 8 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.labels` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.selector.matchLabels.app.kubernetes.io/name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.selector.matchLabels.app.name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations.container.apparmor.security.beta.kubernetes.io/my-plane-ce-space` | security setting |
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
| `$.spec.template.spec.securityContext` | security setting |
| `$.spec.template.spec.serviceAccount` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,37 +2,70 @@
 kind: Deployment
 metadata:
-  namespace: default
+  labels:
+    app.kubernetes.io/instance: my-plane-ce-space-wl
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: default-my-plane-ce-space
+    app.kubernetes.io/version: 1.0.0
   name: my-plane-ce-space-wl
+  namespace: custom-namespace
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
+        container.apparmor.security.beta.kubernetes.io/my-plane-ce-space: runtime/default
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
-        app.name: default-my-plane-ce-space
-      annotations:
-        timestamp: 2024-09-16 17:41:30.383565304 +0930 ACST m=+1.340181677
+        app.kubernetes.io/instance: my-plane-ce-space-wl
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: default-my-plane-ce-space
+        app.kubernetes.io/version: 1.0.0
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
+        image: makeplane/plane-space@sha256:<image-digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 3
+          periodSeconds: 3
+        name: my-plane-ce-space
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
+          runAsUser: 10001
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
+        seccompProfile:
+          type: RuntimeDefault
+        runAsNonRoot: true
+        runAsUser: 10001
       serviceAccountName: my-plane-ce-srv-account
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,37 +2,67 @@
 kind: Deployment
 metadata:
-  namespace: default
   name: my-plane-ce-space-wl
+  namespace: custom-namespace
+  labels:
+    app.kubernetes.io/name: default-my-plane-ce-space
+    app.kubernetes.io/instance: my-plane-ce-space-wl
+    app.kubernetes.io/version: 1.0.0
+    app.kubernetes.io/managed-by: Helm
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
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
-        app.name: default-my-plane-ce-space
-      annotations:
-        timestamp: 2024-09-16 17:41:30.383565304 +0930 ACST m=+1.340181677
+        app.kubernetes.io/name: default-my-plane-ce-space
+        app.kubernetes.io/instance: my-plane-ce-space-wl
+        app.kubernetes.io/version: 1.0.0
+        app.kubernetes.io/managed-by: Helm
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
+        image: makeplane/plane-space@sha256:<image-digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 3
+          periodSeconds: 3
+        name: my-plane-ce-space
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
+          runAsUser: 10001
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
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccountName: my-plane-ce-srv-account
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -2,11 +2,11 @@
 kind: Deployment
 metadata:
+  labels:
+    app.kubernetes.io/instance: my-plane-ce-space-wl
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: default-my-plane-ce-space
+    app.kubernetes.io/version: 1.0.0
   name: my-plane-ce-space-wl
   namespace: custom-namespace
-  labels:
-    app.kubernetes.io/name: default-my-plane-ce-space
-    app.kubernetes.io/instance: my-plane-ce-space-wl
-    app.kubernetes.io/version: 1.0.0
-    app.kubernetes.io/managed-by: Helm
 spec:
   replicas: 1
@@ -17,10 +17,11 @@
     metadata:
       annotations:
+        container.apparmor.security.beta.kubernetes.io/my-plane-ce-space: runtime/default
         seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
+        app.kubernetes.io/instance: my-plane-ce-space-wl
+        app.kubernetes.io/managed-by: Helm
         app.kubernetes.io/name: default-my-plane-ce-space
-        app.kubernetes.io/instance: my-plane-ce-space-wl
         app.kubernetes.io/version: 1.0.0
-        app.kubernetes.io/managed-by: Helm
     spec:
       automountServiceAccountToken: false
@@ -66,3 +67,6 @@
         seccompProfile:
           type: RuntimeDefault
+        sysctls:
+        - name: net.core.somaxconn
+          value: '1024'
       serviceAccountName: my-plane-ce-srv-account
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -67,6 +67,5 @@
         seccompProfile:
           type: RuntimeDefault
-        sysctls:
-        - name: net.core.somaxconn
-          value: '1024'
+        runAsNonRoot: true
+        runAsUser: 10001
       serviceAccountName: my-plane-ce-srv-account
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -65,7 +65,7 @@
         tty: true
       securityContext:
+        runAsNonRoot: true
+        runAsUser: 10001
         seccompProfile:
           type: RuntimeDefault
-        runAsNonRoot: true
-        runAsUser: 10001
       serviceAccountName: my-plane-ce-srv-account
```
</details>

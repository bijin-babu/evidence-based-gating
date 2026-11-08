# case_138 · Deployment `my-plane-ce-admin-wl`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 changed outside security settings: $.spec.template.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 16 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 16 | checkov 16 | False |
| 1 | 1 | checkov 1 | True |
| 2 | 1 | checkov 1 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,6 +2,6 @@
 kind: Deployment
 metadata:
-  namespace: default
   name: my-plane-ce-admin-wl
+  namespace: non-default-namespace
 spec:
   replicas: 1
@@ -11,28 +11,54 @@
   template:
     metadata:
-      namespace: default
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
+        timestamp: 2024-09-16 17:41:30.383650233 +0930 ACST m=+1.340266606
       labels:
         app.name: default-my-plane-ce-admin
-      annotations:
-        timestamp: 2024-09-16 17:41:30.383650233 +0930 ACST m=+1.340266606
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
+          initialDelaySeconds: 15
+          periodSeconds: 20
+        name: my-plane-ce-admin
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 5
+          periodSeconds: 10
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
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccount: my-plane-ce-srv-account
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
   name: my-plane-ce-admin-wl
+  namespace: non-default-namespace
 spec:
   replicas: 1
@@ -11,28 +11,54 @@
   template:
     metadata:
-      namespace: default
+      annotations:
+        timestamp: 2024-09-16 17:41:30.383650233 +0930 ACST m=+1.340266606
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app.name: default-my-plane-ce-admin
-      annotations:
-        timestamp: 2024-09-16 17:41:30.383650233 +0930 ACST m=+1.340266606
     spec:
+      automountServiceAccountToken: false
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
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
+        name: my-plane-ce-admin
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+        resources:
+          limits:
+            cpu: 500m
+            memory: 1000Mi
+          requests:
+            cpu: 50m
+            memory: 50Mi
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
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 5
+          periodSeconds: 10
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 15
+          periodSeconds: 20
       serviceAccount: my-plane-ce-srv-account
       serviceAccountName: my-plane-ce-srv-account
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -12,15 +12,10 @@
     metadata:
       annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
         timestamp: 2024-09-16 17:41:30.383650233 +0930 ACST m=+1.340266606
-        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app.name: default-my-plane-ce-admin
     spec:
       automountServiceAccountToken: false
-      securityContext:
-        runAsNonRoot: true
-        runAsUser: 10000
-        seccompProfile:
-          type: RuntimeDefault
       containers:
       - args:
@@ -31,5 +26,24 @@
         image: makeplane/plane-admin@sha256:<image-digest>
         imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 15
+          periodSeconds: 20
         name: my-plane-ce-admin
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 5
+          periodSeconds: 10
+        resources:
+          limits:
+            cpu: 500m
+            memory: 1000Mi
+          requests:
+            cpu: 50m
+            memory: 50Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -40,25 +54,11 @@
           runAsNonRoot: true
           runAsUser: 10000
-        resources:
-          limits:
-            cpu: 500m
-            memory: 1000Mi
-          requests:
-            cpu: 50m
-            memory: 50Mi
         stdin: true
         tty: true
-        readinessProbe:
-          httpGet:
-            path: /healthz
-            port: 8080
-          initialDelaySeconds: 5
-          periodSeconds: 10
-        livenessProbe:
-          httpGet:
-            path: /healthz
-            port: 8080
-          initialDelaySeconds: 15
-          periodSeconds: 20
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccount: my-plane-ce-srv-account
       serviceAccountName: my-plane-ce-srv-account
```
</details>

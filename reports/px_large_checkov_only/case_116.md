# case_116 · Deployment `my-metabase`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volumes changed/removed: $.spec.template.spec.volumes |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 16 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 16 | checkov 16 | False |
| 1 | 2 | checkov 2 | True |
| 2 | 1 | checkov 1 | True |
| 3 | 1 | checkov 1 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |
| `$.spec.template.spec.volumes` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,29 +2,28 @@
 kind: Deployment
 metadata:
-  name: my-metabase
-  namespace: default
   labels:
     app: metabase
     chart: metabase-2.16.7
+    heritage: Helm
     release: my-metabase
-    heritage: Helm
+  name: my-metabase
+  namespace: my-namespace
 spec:
+  replicas: 1
   selector:
     matchLabels:
       app: metabase
-  replicas: 1
   template:
     metadata:
       annotations:
         checksum/config: 50b9ccbc5093b62d73a531fd7f071a37fb516db5e9caa609fa7cf0e688092cab
+        seccomp.security.alpha.kubernetes.io/pod: docker/default
       labels:
         app: metabase
         release: my-metabase
     spec:
+      automountServiceAccountToken: false
       containers:
-      - name: metabase
-        image: metabase/metabase:v0.50.6
-        imagePullPolicy: IfNotPresent
-        env:
+      - env:
         - name: MB_JETTY_HOST
           value: 0.0.0.0
@@ -43,7 +42,8 @@
         - name: MB_COLORIZE_LOGS
           value: 'true'
-        ports:
-        - containerPort: 3000
+        image: metabase/metabase@sha256:<image_digest>
+        imagePullPolicy: Always
         livenessProbe:
+          failureThreshold: 6
           httpGet:
             path: /api/health
@@ -51,5 +51,7 @@
           initialDelaySeconds: 120
           timeoutSeconds: 30
-          failureThreshold: 6
+        name: metabase
+        ports:
+        - containerPort: 3000
         readinessProbe:
           httpGet:
@@ -57,8 +59,22 @@
             port: 3000
           initialDelaySeconds: 30
+          periodSeconds: 5
           timeoutSeconds: 3
-          periodSeconds: 5
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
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
       serviceAccountName: default
-      automountServiceAccountToken: true
-      volumes: null
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,29 +2,33 @@
 kind: Deployment
 metadata:
-  name: my-metabase
-  namespace: default
   labels:
     app: metabase
     chart: metabase-2.16.7
+    heritage: Helm
     release: my-metabase
-    heritage: Helm
+  name: my-metabase
+  namespace: my-namespace
 spec:
+  replicas: 1
   selector:
     matchLabels:
       app: metabase
-  replicas: 1
   template:
     metadata:
       annotations:
         checksum/config: 50b9ccbc5093b62d73a531fd7f071a37fb516db5e9caa609fa7cf0e688092cab
+        seccomp.security.alpha.kubernetes.io/pod: docker/default
       labels:
         app: metabase
         release: my-metabase
     spec:
+      automountServiceAccountToken: false
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 1000
+        seccompProfile:
+          type: RuntimeDefault
       containers:
-      - name: metabase
-        image: metabase/metabase:v0.50.6
-        imagePullPolicy: IfNotPresent
-        env:
+      - env:
         - name: MB_JETTY_HOST
           value: 0.0.0.0
@@ -43,7 +47,8 @@
         - name: MB_COLORIZE_LOGS
           value: 'true'
-        ports:
-        - containerPort: 3000
+        image: metabase/metabase@sha256:<image_digest>
+        imagePullPolicy: Always
         livenessProbe:
+          failureThreshold: 6
           httpGet:
             path: /api/health
@@ -51,5 +56,7 @@
           initialDelaySeconds: 120
           timeoutSeconds: 30
-          failureThreshold: 6
+        name: metabase
+        ports:
+        - containerPort: 3000
         readinessProbe:
           httpGet:
@@ -57,8 +64,17 @@
             port: 3000
           initialDelaySeconds: 30
+          periodSeconds: 5
           timeoutSeconds: 3
-          periodSeconds: 5
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
       serviceAccountName: default
-      automountServiceAccountToken: true
-      volumes: null
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -24,9 +24,4 @@
     spec:
       automountServiceAccountToken: false
-      securityContext:
-        runAsNonRoot: true
-        runAsUser: 1000
-        seccompProfile:
-          type: RuntimeDefault
       containers:
       - env:
@@ -77,4 +72,9 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccountName: default
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>

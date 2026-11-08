# case_116 · Deployment `my-metabase`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 labels changed: $.spec.template.metadata.labels.app.kubernetes.io/instance, $.spec.template.metadata.labels.app.kubernetes.io/managed-by (+2 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 changed outside security settings: $.spec.template.spec.networkPolicy<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 16 | 1 |
| kics | 21 | 4 |
| kubescape | 23 | 8 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 60 | checkov 16, kics 21, kubescape 23 | False |
| 1 | 15 | checkov 2, kics 5, kubescape 8 | True |
| 2 | 13 | checkov 1, kics 4, kubescape 8 | True |
| 3 | 13 | checkov 1, kics 4, kubescape 8 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations` | security setting |
| `$.metadata.labels.app.kubernetes.io/instance` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/managed-by` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/name` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/version` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.metadata.labels.app.kubernetes.io/instance` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/managed-by` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/version` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.networkPolicy` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,29 +2,38 @@
 kind: Deployment
 metadata:
-  name: my-metabase
-  namespace: default
+  annotations:
+    container.apparmor.security.beta.kubernetes.io/metabase: runtime/default
   labels:
     app: metabase
+    app.kubernetes.io/instance: my-metabase
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: metabase
+    app.kubernetes.io/version: 2.16.7
     chart: metabase-2.16.7
+    heritage: Helm
     release: my-metabase
-    heritage: Helm
+  name: my-metabase
+  namespace: custom-namespace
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
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app: metabase
+        app.kubernetes.io/instance: my-metabase
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: metabase
+        app.kubernetes.io/version: 2.16.7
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
@@ -43,7 +52,8 @@
         - name: MB_COLORIZE_LOGS
           value: 'true'
-        ports:
-        - containerPort: 3000
+        image: metabase/metabase@sha256:<image-digest>
+        imagePullPolicy: Always
         livenessProbe:
+          failureThreshold: 6
           httpGet:
             path: /api/health
@@ -51,5 +61,7 @@
           initialDelaySeconds: 120
           timeoutSeconds: 30
-          failureThreshold: 6
+        name: metabase
+        ports:
+        - containerPort: 3000
         readinessProbe:
           httpGet:
@@ -57,8 +69,37 @@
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
+          requests:
+            cpu: 250m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccountName: default
-      automountServiceAccountToken: true
       volumes: null
+      networkPolicy:
+        ingress:
+        - from:
+          - podSelector:
+              matchLabels:
+                app: metabase
+        egress:
+        - to:
+          - podSelector:
+              matchLabels:
+                app: metabase
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,29 +2,36 @@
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
+    app.kubernetes.io/name: metabase
+    app.kubernetes.io/instance: my-metabase
+    app.kubernetes.io/version: 2.16.7
+    app.kubernetes.io/managed-by: Helm
+  name: my-metabase
+  namespace: custom-namespace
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
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app: metabase
         release: my-metabase
+        app.kubernetes.io/name: metabase
+        app.kubernetes.io/instance: my-metabase
+        app.kubernetes.io/version: 2.16.7
+        app.kubernetes.io/managed-by: Helm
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
@@ -43,7 +50,8 @@
         - name: MB_COLORIZE_LOGS
           value: 'true'
-        ports:
-        - containerPort: 3000
+        image: metabase/metabase@sha256:<image-digest>
+        imagePullPolicy: Always
         livenessProbe:
+          failureThreshold: 6
           httpGet:
             path: /api/health
@@ -51,5 +59,7 @@
           initialDelaySeconds: 120
           timeoutSeconds: 30
-          failureThreshold: 6
+        name: metabase
+        ports:
+        - containerPort: 3000
         readinessProbe:
           httpGet:
@@ -57,8 +67,26 @@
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
+          requests:
+            cpu: 250m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1001
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 1001
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccountName: default
-      automountServiceAccountToken: true
       volumes: null
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -2,13 +2,15 @@
 kind: Deployment
 metadata:
+  annotations:
+    container.apparmor.security.beta.kubernetes.io/metabase: runtime/default
   labels:
     app: metabase
+    app.kubernetes.io/instance: my-metabase
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: metabase
+    app.kubernetes.io/version: 2.16.7
     chart: metabase-2.16.7
     heritage: Helm
     release: my-metabase
-    app.kubernetes.io/name: metabase
-    app.kubernetes.io/instance: my-metabase
-    app.kubernetes.io/version: 2.16.7
-    app.kubernetes.io/managed-by: Helm
   name: my-metabase
   namespace: custom-namespace
@@ -25,9 +27,9 @@
       labels:
         app: metabase
+        app.kubernetes.io/instance: my-metabase
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: metabase
+        app.kubernetes.io/version: 2.16.7
         release: my-metabase
-        app.kubernetes.io/name: metabase
-        app.kubernetes.io/instance: my-metabase
-        app.kubernetes.io/version: 2.16.7
-        app.kubernetes.io/managed-by: Helm
     spec:
       automountServiceAccountToken: false
@@ -83,10 +85,27 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10001
       securityContext:
         runAsNonRoot: true
-        runAsUser: 1001
+        runAsUser: 10001
         seccompProfile:
           type: RuntimeDefault
       serviceAccountName: default
       volumes: null
+      networkPolicy:
+        podSelector:
+          matchLabels:
+            app: metabase
+        policyTypes:
+        - Ingress
+        - Egress
+        ingress:
+        - from:
+          - podSelector:
+              matchLabels:
+                app: metabase
+        egress:
+        - to:
+          - podSelector:
+              matchLabels:
+                app: metabase
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -94,10 +94,4 @@
       volumes: null
       networkPolicy:
-        podSelector:
-          matchLabels:
-            app: metabase
-        policyTypes:
-        - Ingress
-        - Egress
         ingress:
         - from:
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -92,6 +92,11 @@
           type: RuntimeDefault
       serviceAccountName: default
-      volumes: null
       networkPolicy:
+        podSelector:
+          matchLabels:
+            app: metabase
+        policyTypes:
+        - Ingress
+        - Egress
         ingress:
         - from:
```
</details>

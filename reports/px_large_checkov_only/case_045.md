# case_045 · Deployment `my-ollama`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image |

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
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.cpu` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.memory` | security setting |
| `$.spec.template.spec.containers[0].resources.requests.cpu` | security setting |
| `$.spec.template.spec.containers[0].resources.requests.memory` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,46 +2,37 @@
 kind: Deployment
 metadata:
+  labels:
+    app.kubernetes.io/instance: my-ollama
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: ollama
+    app.kubernetes.io/version: 0.3.10
+    helm.sh/chart: ollama-0.58.0
   name: my-ollama
-  labels:
-    helm.sh/chart: ollama-0.58.0
-    app.kubernetes.io/name: ollama
-    app.kubernetes.io/instance: my-ollama
-    app.kubernetes.io/version: 0.3.10
-    app.kubernetes.io/managed-by: Helm
+  namespace: my-namespace
 spec:
   replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-ollama
       app.kubernetes.io/name: ollama
-      app.kubernetes.io/instance: my-ollama
   template:
     metadata:
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
+        app.kubernetes.io/instance: my-ollama
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: ollama
+        app.kubernetes.io/version: 0.3.10
         helm.sh/chart: ollama-0.58.0
-        app.kubernetes.io/name: ollama
-        app.kubernetes.io/instance: my-ollama
-        app.kubernetes.io/version: 0.3.10
-        app.kubernetes.io/managed-by: Helm
     spec:
-      serviceAccountName: my-ollama
-      securityContext: {}
+      automountServiceAccountToken: false
       containers:
-      - name: ollama
-        securityContext: {}
-        image: ollama/ollama:0.3.10
-        imagePullPolicy: IfNotPresent
-        ports:
-        - name: http
-          containerPort: 11434
-          protocol: TCP
+      - args: null
         env: null
-        args: null
-        resources:
-          limits: {}
-          requests: {}
-        volumeMounts:
-        - name: ollama-data
-          mountPath: /root/.ollama
+        image: ollama/ollama@sha256:<image_digest>
+        imagePullPolicy: Always
         livenessProbe:
+          failureThreshold: 6
           httpGet:
             path: /
@@ -49,8 +40,13 @@
           initialDelaySeconds: 60
           periodSeconds: 10
+          successThreshold: 1
           timeoutSeconds: 5
-          successThreshold: 1
+        name: ollama
+        ports:
+        - containerPort: 11434
+          name: http
+          protocol: TCP
+        readinessProbe:
           failureThreshold: 6
-        readinessProbe:
           httpGet:
             path: /
@@ -58,8 +54,31 @@
           initialDelaySeconds: 30
           periodSeconds: 5
+          successThreshold: 1
           timeoutSeconds: 3
-          successThreshold: 1
-          failureThreshold: 6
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
+          runAsUser: 10000
+        volumeMounts:
+        - mountPath: /root/.ollama
+          name: ollama-data
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-ollama
       volumes:
-      - name: ollama-data
-        emptyDir: {}
+      - emptyDir: {}
+        name: ollama-data
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,46 +2,37 @@
 kind: Deployment
 metadata:
+  labels:
+    app.kubernetes.io/instance: my-ollama
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: ollama
+    app.kubernetes.io/version: 0.3.10
+    helm.sh/chart: ollama-0.58.0
   name: my-ollama
-  labels:
-    helm.sh/chart: ollama-0.58.0
-    app.kubernetes.io/name: ollama
-    app.kubernetes.io/instance: my-ollama
-    app.kubernetes.io/version: 0.3.10
-    app.kubernetes.io/managed-by: Helm
+  namespace: my-namespace
 spec:
   replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-ollama
       app.kubernetes.io/name: ollama
-      app.kubernetes.io/instance: my-ollama
   template:
     metadata:
       labels:
+        app.kubernetes.io/instance: my-ollama
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: ollama
+        app.kubernetes.io/version: 0.3.10
         helm.sh/chart: ollama-0.58.0
-        app.kubernetes.io/name: ollama
-        app.kubernetes.io/instance: my-ollama
-        app.kubernetes.io/version: 0.3.10
-        app.kubernetes.io/managed-by: Helm
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
-      serviceAccountName: my-ollama
-      securityContext: {}
+      automountServiceAccountToken: false
       containers:
-      - name: ollama
-        securityContext: {}
-        image: ollama/ollama:0.3.10
-        imagePullPolicy: IfNotPresent
-        ports:
-        - name: http
-          containerPort: 11434
-          protocol: TCP
+      - args: null
         env: null
-        args: null
-        resources:
-          limits: {}
-          requests: {}
-        volumeMounts:
-        - name: ollama-data
-          mountPath: /root/.ollama
+        image: ollama/ollama@sha256:<image_digest>
+        imagePullPolicy: Always
         livenessProbe:
+          failureThreshold: 6
           httpGet:
             path: /
@@ -49,8 +40,13 @@
           initialDelaySeconds: 60
           periodSeconds: 10
+          successThreshold: 1
           timeoutSeconds: 5
-          successThreshold: 1
+        name: ollama
+        ports:
+        - containerPort: 11434
+          name: http
+          protocol: TCP
+        readinessProbe:
           failureThreshold: 6
-        readinessProbe:
           httpGet:
             path: /
@@ -58,8 +54,31 @@
           initialDelaySeconds: 30
           periodSeconds: 5
+          successThreshold: 1
           timeoutSeconds: 3
-          successThreshold: 1
-          failureThreshold: 6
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
+        volumeMounts:
+        - mountPath: /root/.ollama
+          name: ollama-data
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 1001
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-ollama
       volumes:
-      - name: ollama-data
-        emptyDir: {}
+      - emptyDir: {}
+        name: ollama-data
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -18,4 +18,6 @@
   template:
     metadata:
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app.kubernetes.io/instance: my-ollama
@@ -24,6 +26,4 @@
         app.kubernetes.io/version: 0.3.10
         helm.sh/chart: ollama-0.58.0
-      annotations:
-        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       automountServiceAccountToken: false
@@ -70,5 +70,5 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /root/.ollama
@@ -76,5 +76,5 @@
       securityContext:
         runAsNonRoot: true
-        runAsUser: 1001
+        runAsUser: 10000
         seccompProfile:
           type: RuntimeDefault
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>

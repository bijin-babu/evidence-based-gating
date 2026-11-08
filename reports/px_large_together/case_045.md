# case_045 · Deployment `my-ollama`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts[0].readOnly |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 16 | 1 |
| kics | 19 | 5 |
| kubescape | 22 | 8 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 57 | checkov 16, kics 19, kubescape 22 | False |
| 1 | 16 | checkov 2, kics 6, kubescape 8 | True |
| 2 | 14 | checkov 1, kics 5, kubescape 8 | True |
| 3 | 14 | checkov 1, kics 5, kubescape 8 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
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
| `$.spec.template.spec.containers[0].volumeMounts[0].readOnly` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,46 +2,35 @@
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
+        image: ollama/ollama@sha256:<digest>
+        imagePullPolicy: Always
         livenessProbe:
+          failureThreshold: 6
           httpGet:
             path: /
@@ -49,8 +38,13 @@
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
@@ -58,8 +52,32 @@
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
+          readOnly: true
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
@@ -2,46 +2,34 @@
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
     spec:
-      serviceAccountName: my-ollama
-      securityContext: {}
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
+        image: ollama/ollama@sha256:<digest>
+        imagePullPolicy: Always
         livenessProbe:
+          failureThreshold: 6
           httpGet:
             path: /
@@ -49,8 +37,13 @@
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
@@ -58,8 +51,32 @@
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
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
+          capabilities:
+            drop:
+            - ALL
+        volumeMounts:
+        - mountPath: /root/.ollama
+          name: ollama-data
+      securityContext:
+        runAsUser: 1000
+        runAsNonRoot: true
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-ollama
+      automountServiceAccountToken: false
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
@@ -25,4 +25,5 @@
         helm.sh/chart: ollama-0.58.0
     spec:
+      automountServiceAccountToken: false
       containers:
       - args: null
@@ -62,20 +63,19 @@
         securityContext:
           allowPrivilegeEscalation: false
-          readOnlyRootFilesystem: true
-          runAsNonRoot: true
-          runAsUser: 1000
           capabilities:
             drop:
             - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /root/.ollama
           name: ollama-data
       securityContext:
-        runAsUser: 1000
         runAsNonRoot: true
+        runAsUser: 10000
         seccompProfile:
           type: RuntimeDefault
       serviceAccountName: my-ollama
-      automountServiceAccountToken: false
       volumes:
       - emptyDir: {}
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -72,4 +72,5 @@
         - mountPath: /root/.ollama
           name: ollama-data
+          readOnly: true
       securityContext:
         runAsNonRoot: true
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
(no change)
```
</details>

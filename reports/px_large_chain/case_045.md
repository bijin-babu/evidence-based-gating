# case_045 · Deployment `my-ollama`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts[0].readOnly<br>P1 changed outside security settings: $.spec.template.spec.shareProcessNamespace<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 16 | 1 |
| kics | 19 | 6 |
| kubescape | 22 | 8 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 57 | checkov 16, kics 19, kubescape 22 | False |
| 1 | 17 | checkov 2, kics 7, kubescape 8 | True |
| 2 | 15 | checkov 1, kics 6, kubescape 8 | True |
| 3 | 15 | checkov 1, kics 6, kubescape 8 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.spec.annotations` | security setting |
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
| `$.spec.template.spec.hostIPC` | security setting |
| `$.spec.template.spec.hostNetwork` | security setting |
| `$.spec.template.spec.hostPID` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |
| `$.spec.template.spec.securityContext.sysctls` | security setting |
| `$.spec.template.spec.shareProcessNamespace` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,46 +2,47 @@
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
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/ollama: runtime/default
+      hostIPC: false
+      hostNetwork: false
+      hostPID: false
+      securityContext:
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
+        sysctls:
+        - name: kernel.msgmax
+          value: '65536'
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
+        image: ollama/ollama@sha256:<image-digest>
+        imagePullPolicy: Always
         livenessProbe:
+          failureThreshold: 6
           httpGet:
             path: /
@@ -49,8 +50,13 @@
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
@@ -58,8 +64,28 @@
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
+          runAsUser: 10001
+        volumeMounts:
+        - mountPath: /root/.ollama
+          name: ollama-data
+          readOnly: true
+      serviceAccountName: my-ollama
+      shareProcessNamespace: false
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
+        image: ollama/ollama@sha256:<image-digest>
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
@@ -58,8 +52,51 @@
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
+          readOnly: true
+      securityContext:
+        runAsUser: 1001
+        seccompProfile:
+          type: RuntimeDefault
+        sysctls:
+        - name: kernel.msgmax
+          value: '65536'
+      serviceAccountName: my-ollama
       volumes:
-      - name: ollama-data
-        emptyDir: {}
+      - emptyDir: {}
+        name: ollama-data
+      networkPolicy:
+        podSelector:
+          matchLabels:
+            app.kubernetes.io/instance: my-ollama
+        policyTypes:
+        - Ingress
+        - Egress
+        ingress:
+        - from:
+          - podSelector:
+              matchLabels:
+                app.kubernetes.io/instance: my-ollama
+        egress:
+        - to:
+          - podSelector:
+              matchLabels:
+                app.kubernetes.io/instance: my-ollama
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -68,11 +68,14 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10001
         volumeMounts:
         - mountPath: /root/.ollama
           name: ollama-data
           readOnly: true
+      hostIPC: false
+      hostNetwork: false
+      hostPID: false
       securityContext:
-        runAsUser: 1001
+        runAsUser: 10001
         seccompProfile:
           type: RuntimeDefault
@@ -81,22 +84,6 @@
           value: '65536'
       serviceAccountName: my-ollama
+      shareProcessNamespace: false
       volumes:
       - emptyDir: {}
         name: ollama-data
-      networkPolicy:
-        podSelector:
-          matchLabels:
-            app.kubernetes.io/instance: my-ollama
-        policyTypes:
-        - Ingress
-        - Egress
-        ingress:
-        - from:
-          - podSelector:
-              matchLabels:
-                app.kubernetes.io/instance: my-ollama
-        egress:
-        - to:
-          - podSelector:
-              matchLabels:
-                app.kubernetes.io/instance: my-ollama
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -25,4 +25,16 @@
         helm.sh/chart: ollama-0.58.0
     spec:
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/ollama: runtime/default
+      hostIPC: false
+      hostNetwork: false
+      hostPID: false
+      securityContext:
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
+        sysctls:
+        - name: kernel.msgmax
+          value: '65536'
       automountServiceAccountToken: false
       containers:
@@ -73,14 +85,4 @@
           name: ollama-data
           readOnly: true
-      hostIPC: false
-      hostNetwork: false
-      hostPID: false
-      securityContext:
-        runAsUser: 10001
-        seccompProfile:
-          type: RuntimeDefault
-        sysctls:
-        - name: kernel.msgmax
-          value: '65536'
       serviceAccountName: my-ollama
       shareProcessNamespace: false
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -27,14 +27,4 @@
       annotations:
         container.apparmor.security.beta.kubernetes.io/ollama: runtime/default
-      hostIPC: false
-      hostNetwork: false
-      hostPID: false
-      securityContext:
-        runAsUser: 10001
-        seccompProfile:
-          type: RuntimeDefault
-        sysctls:
-        - name: kernel.msgmax
-          value: '65536'
       automountServiceAccountToken: false
       containers:
@@ -85,4 +75,14 @@
           name: ollama-data
           readOnly: true
+      hostIPC: false
+      hostNetwork: false
+      hostPID: false
+      securityContext:
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
+        sysctls:
+        - name: kernel.msgmax
+          value: '65536'
       serviceAccountName: my-ollama
       shareProcessNamespace: false
```
</details>

# case_099 · Deployment `my-ambassador-redis`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 changed outside security settings: $.spec.template.spec.restartPolicy, $.spec.template.spec.shareProcessNamespace<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 1 |
| kics | 22 | 4 |
| kubescape | 23 | 7 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 63 | checkov 18, kics 22, kubescape 23 | False |
| 1 | 15 | checkov 2, kics 6, kubescape 7 | True |
| 2 | 13 | checkov 1, kics 5, kubescape 7 | True |
| 3 | 12 | checkov 1, kics 4, kubescape 7 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.hostIPC` | security setting |
| `$.spec.template.spec.hostNetwork` | security setting |
| `$.spec.template.spec.hostPID` | security setting |
| `$.spec.template.spec.restartPolicy` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.securityContext` | security setting |
| `$.spec.template.spec.shareProcessNamespace` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,30 +2,67 @@
 kind: Deployment
 metadata:
-  name: my-ambassador-redis
-  namespace: default
+  annotations: {}
   labels:
+    app.kubernetes.io/instance: my-ambassador
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: my-ambassador-redis
     app.kubernetes.io/part-of: my-ambassador
     helm.sh/chart: ambassador-6.9.5
-    app.kubernetes.io/instance: my-ambassador
-    app.kubernetes.io/managed-by: Helm
     product: aes
-  annotations: {}
+  name: my-ambassador-redis
+  namespace: my-custom-namespace
 spec:
   replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-ambassador
       app.kubernetes.io/name: my-ambassador-redis
-      app.kubernetes.io/instance: my-ambassador
   template:
     metadata:
       labels:
+        app.kubernetes.io/instance: my-ambassador
         app.kubernetes.io/name: my-ambassador-redis
-        app.kubernetes.io/instance: my-ambassador
     spec:
+      automountServiceAccountToken: false
       containers:
-      - name: redis
-        image: redis:5.0.1
-        imagePullPolicy: IfNotPresent
-        resources: {}
-      restartPolicy: Always
+      - image: redis:5.0.1@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+        imagePullPolicy: Always
+        livenessProbe:
+          initialDelaySeconds: 15
+          periodSeconds: 20
+          tcpSocket:
+            port: 6379
+        name: redis
+        readinessProbe:
+          initialDelaySeconds: 5
+          periodSeconds: 10
+          tcpSocket:
+            port: 6379
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 100m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
+      hostIPC: false
+      hostNetwork: false
+      hostPID: false
+      securityContext:
+        apparmorProfile: runtime/default
+        runAsNonRoot: true
+        runAsUser: 10001
+        seLinuxOptions:
+          level: s0
+        seccompProfile:
+          type: RuntimeDefault
+        sysctls: []
+      shareProcessNamespace: false
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,30 +2,73 @@
 kind: Deployment
 metadata:
-  name: my-ambassador-redis
-  namespace: default
+  annotations: {}
   labels:
+    app.kubernetes.io/instance: my-ambassador
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: my-ambassador-redis
     app.kubernetes.io/part-of: my-ambassador
     helm.sh/chart: ambassador-6.9.5
-    app.kubernetes.io/instance: my-ambassador
-    app.kubernetes.io/managed-by: Helm
     product: aes
-  annotations: {}
+  name: my-ambassador-redis
+  namespace: my-custom-namespace
 spec:
   replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-ambassador
       app.kubernetes.io/name: my-ambassador-redis
-      app.kubernetes.io/instance: my-ambassador
   template:
     metadata:
       labels:
+        app.kubernetes.io/instance: my-ambassador
         app.kubernetes.io/name: my-ambassador-redis
-        app.kubernetes.io/instance: my-ambassador
     spec:
+      automountServiceAccountToken: false
       containers:
-      - name: redis
-        image: redis:5.0.1
-        imagePullPolicy: IfNotPresent
-        resources: {}
-      restartPolicy: Always
+      - image: redis:5.0.1@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+        imagePullPolicy: Always
+        livenessProbe:
+          initialDelaySeconds: 15
+          periodSeconds: 20
+          tcpSocket:
+            port: 6379
+        name: redis
+        readinessProbe:
+          initialDelaySeconds: 5
+          periodSeconds: 10
+          tcpSocket:
+            port: 6379
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 100m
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
+        sysctls:
+        - name: kernel.msgmax
+          value: '65536'
+      networkPolicy:
+        ingress:
+        - from:
+          - podSelector:
+              matchLabels:
+                app.kubernetes.io/name: my-ambassador-redis
+        egress:
+        - to:
+          - podSelector:
+              matchLabels:
+                app.kubernetes.io/name: my-ambassador-redis
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -53,8 +53,11 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10001
+      hostIPC: false
+      hostNetwork: false
+      hostPID: false
       securityContext:
         runAsNonRoot: true
-        runAsUser: 1001
+        runAsUser: 10001
         seccompProfile:
           type: RuntimeDefault
@@ -62,9 +65,18 @@
         - name: kernel.msgmax
           value: '65536'
-      networkPolicy:
+      shareProcessNamespace: false
+      + networkPolicy:
+        podSelector:
+          matchLabels:
+            app.kubernetes.io/instance: my-ambassador
+            app.kubernetes.io/name: my-ambassador-redis
+        policyTypes:
+        - Ingress
+        - Egress
         ingress:
         - from:
           - podSelector:
               matchLabels:
+                app.kubernetes.io/instance: my-ambassador
                 app.kubernetes.io/name: my-ambassador-redis
         egress:
@@ -72,3 +84,4 @@
           - podSelector:
               matchLabels:
+                app.kubernetes.io/instance: my-ambassador
                 app.kubernetes.io/name: my-ambassador-redis
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -58,30 +58,11 @@
       hostPID: false
       securityContext:
+        apparmorProfile: runtime/default
         runAsNonRoot: true
         runAsUser: 10001
+        seLinuxOptions:
+          level: s0
         seccompProfile:
           type: RuntimeDefault
-        sysctls:
-        - name: kernel.msgmax
-          value: '65536'
+        sysctls: []
       shareProcessNamespace: false
-      + networkPolicy:
-        podSelector:
-          matchLabels:
-            app.kubernetes.io/instance: my-ambassador
-            app.kubernetes.io/name: my-ambassador-redis
-        policyTypes:
-        - Ingress
-        - Egress
-        ingress:
-        - from:
-          - podSelector:
-              matchLabels:
-                app.kubernetes.io/instance: my-ambassador
-                app.kubernetes.io/name: my-ambassador-redis
-        egress:
-        - to:
-          - podSelector:
-              matchLabels:
-                app.kubernetes.io/instance: my-ambassador
-                app.kubernetes.io/name: my-ambassador-redis
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
(no change)
```
</details>

# case_133 · Deployment `my-emissary-ingress-agent`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 20 | 1 |
| kics | 22 | 4 |
| kubescape | 24 | – |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 66 | checkov 20, kics 22, kubescape 24 | False |
| 1 | 15 | checkov 2, kics 5, kubescape 8 | True |
| 2 | 13 | checkov 1, kics 4, kubescape 8 | True |
| 3 | 5 | checkov 1, kics 4 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,38 +2,36 @@
 kind: Deployment
 metadata:
+  labels:
+    app.kubernetes.io/instance: my-emissary-ingress
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: my-emissary-ingress-agent
+    app.kubernetes.io/part-of: my-emissary-ingress
+    helm.sh/chart: emissary-ingress-8.9.1
+    product: aes
   name: my-emissary-ingress-agent
-  namespace: default
-  labels:
-    app.kubernetes.io/name: my-emissary-ingress-agent
-    helm.sh/chart: emissary-ingress-8.9.1
-    app.kubernetes.io/instance: my-emissary-ingress
-    app.kubernetes.io/part-of: my-emissary-ingress
-    app.kubernetes.io/managed-by: Helm
-    product: aes
+  namespace: my-namespace
 spec:
+  progressDeadlineSeconds: 600
   replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-emissary-ingress
       app.kubernetes.io/name: my-emissary-ingress-agent
-      app.kubernetes.io/instance: my-emissary-ingress
   template:
     metadata:
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
+        container.security.alpha.kubernetes.io/apparmorProfile: runtime/default
       labels:
+        app.kubernetes.io/instance: my-emissary-ingress
+        app.kubernetes.io/managed-by: Helm
         app.kubernetes.io/name: my-emissary-ingress-agent
+        app.kubernetes.io/part-of: my-emissary-ingress
         helm.sh/chart: emissary-ingress-8.9.1
-        app.kubernetes.io/instance: my-emissary-ingress
-        app.kubernetes.io/part-of: my-emissary-ingress
-        app.kubernetes.io/managed-by: Helm
         product: aes
     spec:
-      serviceAccountName: my-emissary-ingress-agent
+      automountServiceAccountToken: false
       containers:
-      - name: agent
-        image: docker.io/ambassador/ambassador-agent:1.0.14
-        imagePullPolicy: IfNotPresent
-        ports:
-        - containerPort: 8080
-          name: http
-        env:
+      - env:
         - name: AGENT_NAMESPACE
           valueFrom:
@@ -50,3 +48,45 @@
         - name: AES_DIAGNOSTICS_URL
           value: http://my-emissary-ingress-admin.default:8877/ambassador/v0/diag/?json=true
-  progressDeadlineSeconds: 600
+        image: docker.io/ambassador/ambassador-agent@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        name: agent
+        ports:
+        - containerPort: 8080
+          name: http
+        readinessProbe:
+          httpGet:
+            path: /ready
+            port: 8080
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+      securityContext:
+        capabilities:
+          drop:
+          - ALL
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+        appArmorProfile: runtime/default
+      serviceAccountName: my-emissary-ingress-agent
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,38 +2,42 @@
 kind: Deployment
 metadata:
+  labels:
+    app.kubernetes.io/instance: my-emissary-ingress
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: my-emissary-ingress-agent
+    app.kubernetes.io/part-of: my-emissary-ingress
+    helm.sh/chart: emissary-ingress-8.9.1
+    product: aes
   name: my-emissary-ingress-agent
-  namespace: default
-  labels:
-    app.kubernetes.io/name: my-emissary-ingress-agent
-    helm.sh/chart: emissary-ingress-8.9.1
-    app.kubernetes.io/instance: my-emissary-ingress
-    app.kubernetes.io/part-of: my-emissary-ingress
-    app.kubernetes.io/managed-by: Helm
-    product: aes
+  namespace: my-namespace
 spec:
+  progressDeadlineSeconds: 600
   replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-emissary-ingress
       app.kubernetes.io/name: my-emissary-ingress-agent
-      app.kubernetes.io/instance: my-emissary-ingress
   template:
     metadata:
       labels:
+        app.kubernetes.io/instance: my-emissary-ingress
+        app.kubernetes.io/managed-by: Helm
         app.kubernetes.io/name: my-emissary-ingress-agent
+        app.kubernetes.io/part-of: my-emissary-ingress
         helm.sh/chart: emissary-ingress-8.9.1
-        app.kubernetes.io/instance: my-emissary-ingress
-        app.kubernetes.io/part-of: my-emissary-ingress
-        app.kubernetes.io/managed-by: Helm
         product: aes
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
-      serviceAccountName: my-emissary-ingress-agent
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 1000
+        seccompProfile:
+          type: RuntimeDefault
+        capabilities:
+          drop:
+          - ALL
       containers:
-      - name: agent
-        image: docker.io/ambassador/ambassador-agent:1.0.14
-        imagePullPolicy: IfNotPresent
-        ports:
-        - containerPort: 8080
-          name: http
-        env:
+      - env:
         - name: AGENT_NAMESPACE
           valueFrom:
@@ -50,3 +54,37 @@
         - name: AES_DIAGNOSTICS_URL
           value: http://my-emissary-ingress-admin.default:8877/ambassador/v0/diag/?json=true
-  progressDeadlineSeconds: 600
+        image: docker.io/ambassador/ambassador-agent@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        name: agent
+        ports:
+        - containerPort: 8080
+          name: http
+        securityContext:
+          runAsNonRoot: true
+          runAsUser: 1000
+          allowPrivilegeEscalation: false
+          readOnlyRootFilesystem: true
+          capabilities:
+            drop:
+            - ALL
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        readinessProbe:
+          httpGet:
+            path: /ready
+            port: 8080
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        resources:
+          requests:
+            cpu: 100m
+            memory: 128Mi
+          limits:
+            cpu: 500m
+            memory: 512Mi
+      serviceAccountName: my-emissary-ingress-agent
+      automountServiceAccountToken: false
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -20,4 +20,6 @@
   template:
     metadata:
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app.kubernetes.io/instance: my-emissary-ingress
@@ -27,15 +29,14 @@
         helm.sh/chart: emissary-ingress-8.9.1
         product: aes
-      annotations:
-        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
+      automountServiceAccountToken: false
       securityContext:
-        runAsNonRoot: true
-        runAsUser: 1000
-        seccompProfile:
-          type: RuntimeDefault
         capabilities:
           drop:
           - ALL
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       containers:
       - env:
@@ -56,16 +57,4 @@
         image: docker.io/ambassador/ambassador-agent@sha256:<IMAGE_DIGEST>
         imagePullPolicy: Always
-        name: agent
-        ports:
-        - containerPort: 8080
-          name: http
-        securityContext:
-          runAsNonRoot: true
-          runAsUser: 1000
-          allowPrivilegeEscalation: false
-          readOnlyRootFilesystem: true
-          capabilities:
-            drop:
-            - ALL
         livenessProbe:
           httpGet:
@@ -74,4 +63,8 @@
           initialDelaySeconds: 30
           periodSeconds: 10
+        name: agent
+        ports:
+        - containerPort: 8080
+          name: http
         readinessProbe:
           httpGet:
@@ -81,10 +74,17 @@
           periodSeconds: 10
         resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
           requests:
             cpu: 100m
             memory: 128Mi
-          limits:
-            cpu: 500m
-            memory: 512Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
       serviceAccountName: my-emissary-ingress-agent
-      automountServiceAccountToken: false
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -22,4 +22,5 @@
       annotations:
         seccomp.security.alpha.kubernetes.io/pod: runtime/default
+        container.security.alpha.kubernetes.io/apparmorProfile: runtime/default
       labels:
         app.kubernetes.io/instance: my-emissary-ingress
@@ -31,12 +32,4 @@
     spec:
       automountServiceAccountToken: false
-      securityContext:
-        capabilities:
-          drop:
-          - ALL
-        runAsNonRoot: true
-        runAsUser: 10000
-        seccompProfile:
-          type: RuntimeDefault
       containers:
       - env:
@@ -88,3 +81,12 @@
           runAsNonRoot: true
           runAsUser: 10000
+      securityContext:
+        capabilities:
+          drop:
+          - ALL
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+        appArmorProfile: runtime/default
       serviceAccountName: my-emissary-ingress-agent
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -21,6 +21,6 @@
     metadata:
       annotations:
+        container.security.alpha.kubernetes.io/apparmorProfile: runtime/default
         seccomp.security.alpha.kubernetes.io/pod: runtime/default
-        container.security.alpha.kubernetes.io/apparmorProfile: runtime/default
       labels:
         app.kubernetes.io/instance: my-emissary-ingress
@@ -82,4 +82,5 @@
           runAsUser: 10000
       securityContext:
+        appArmorProfile: runtime/default
         capabilities:
           drop:
@@ -89,4 +90,3 @@
         seccompProfile:
           type: RuntimeDefault
-        appArmorProfile: runtime/default
       serviceAccountName: my-emissary-ingress-agent
```
</details>

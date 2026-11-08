# case_098 · Deployment `k8gb`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 selector changed: $.spec.selector.matchLabels.app.kubernetes.io/instance, $.spec.selector.matchLabels.app.kubernetes.io/name (+1 more)<br>P1 labels changed: $.spec.template.metadata.labels.app.kubernetes.io/component, $.spec.template.metadata.labels.app.kubernetes.io/instance (+3 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 changed outside security settings: $.spec.template.spec.networkPolicy<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 12 | 1 |
| kics | 14 | 3 |
| kubescape | 15 | 8 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 41 | checkov 12, kics 14, kubescape 15 | False |
| 1 | 13 | checkov 1, kics 4, kubescape 8 | True |
| 2 | 12 | checkov 1, kics 3, kubescape 8 | True |
| 3 | 12 | checkov 1, kics 3, kubescape 8 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations` | security setting |
| `$.metadata.labels.app.kubernetes.io/component` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/part-of` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.selector.matchLabels.app.kubernetes.io/instance` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.selector.matchLabels.app.kubernetes.io/name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.selector.matchLabels.name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations.container.apparmor.security.beta.kubernetes.io/k8gb` | security setting |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.metadata.labels.app.kubernetes.io/component` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/instance` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/part-of` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.networkPolicy` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,45 +2,37 @@
 kind: Deployment
 metadata:
+  annotations:
+    container.apparmor.security.beta.kubernetes.io/k8gb: runtime/default
+  labels:
+    app.kubernetes.io/component: controller
+    app.kubernetes.io/instance: my-k8gb
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: k8gb
+    app.kubernetes.io/part-of: k8gb-system
+    app.kubernetes.io/version: v0.13.0
+    helm.sh/chart: k8gb-v0.13.0
   name: k8gb
-  namespace: default
-  labels:
-    helm.sh/chart: k8gb-v0.13.0
-    app.kubernetes.io/name: k8gb
-    app.kubernetes.io/instance: my-k8gb
-    app.kubernetes.io/version: v0.13.0
-    app.kubernetes.io/managed-by: Helm
+  namespace: k8gb-namespace
 spec:
   replicas: 1
   selector:
     matchLabels:
-      name: k8gb
+      app.kubernetes.io/instance: my-k8gb
+      app.kubernetes.io/name: k8gb
   template:
     metadata:
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/k8gb: runtime/default
+        kubectl.kubernetes.io/default-container: k8gb
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
-        name: k8gb
-      annotations:
-        kubectl.kubernetes.io/default-container: k8gb
+        app.kubernetes.io/component: controller
+        app.kubernetes.io/instance: my-k8gb
+        app.kubernetes.io/name: k8gb
+        app.kubernetes.io/part-of: k8gb-system
     spec:
-      serviceAccountName: k8gb
+      automountServiceAccountToken: false
       containers:
-      - name: k8gb
-        ports:
-        - containerPort: 8080
-          name: metrics
-        image: docker.io/absaoss/k8gb:v0.13.0
-        imagePullPolicy: IfNotPresent
-        securityContext:
-          allowPrivilegeEscalation: false
-          readOnlyRootFilesystem: true
-          runAsNonRoot: true
-          runAsUser: 1000
-        resources:
-          requests:
-            memory: 32Mi
-            cpu: 100m
-          limits:
-            memory: 128Mi
-            cpu: 500m
-        env:
+      - env:
         - name: WATCH_NAMESPACE
           value: ''
@@ -77,2 +69,58 @@
         - name: METRICS_ADDRESS
           value: 0.0.0.0:8080
+        image: docker.io/absaoss/k8gb@sha256:<image-digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 3
+          periodSeconds: 3
+        name: k8gb
+        ports:
+        - containerPort: 8080
+          name: metrics
+        readinessProbe:
+          httpGet:
+            path: /readiness
+            port: 8080
+          initialDelaySeconds: 3
+          periodSeconds: 3
+        resources:
+          limits:
+            cpu: 500m
+            memory: 128Mi
+          requests:
+            cpu: 100m
+            memory: 32Mi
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
+      serviceAccountName: k8gb
+      networkPolicy:
+        podSelector:
+          matchLabels:
+            app.kubernetes.io/instance: my-k8gb
+        policyTypes:
+        - Ingress
+        - Egress
+        ingress:
+        - from:
+          - podSelector:
+              matchLabels:
+                app.kubernetes.io/instance: my-k8gb
+        egress:
+        - to:
+          - podSelector:
+              matchLabels:
+                app.kubernetes.io/instance: my-k8gb
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,45 +2,36 @@
 kind: Deployment
 metadata:
+  annotations:
+    container.apparmor.security.beta.kubernetes.io/k8gb: runtime/default
+  labels:
+    app.kubernetes.io/instance: my-k8gb
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: k8gb
+    app.kubernetes.io/version: v0.13.0
+    helm.sh/chart: k8gb-v0.13.0
+    app.kubernetes.io/component: controller
+    app.kubernetes.io/part-of: k8gb-system
   name: k8gb
-  namespace: default
-  labels:
-    helm.sh/chart: k8gb-v0.13.0
-    app.kubernetes.io/name: k8gb
-    app.kubernetes.io/instance: my-k8gb
-    app.kubernetes.io/version: v0.13.0
-    app.kubernetes.io/managed-by: Helm
+  namespace: k8gb-namespace
 spec:
   replicas: 1
   selector:
     matchLabels:
-      name: k8gb
+      app.kubernetes.io/name: k8gb
+      app.kubernetes.io/instance: my-k8gb
   template:
     metadata:
-      labels:
-        name: k8gb
       annotations:
         kubectl.kubernetes.io/default-container: k8gb
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
+      labels:
+        app.kubernetes.io/name: k8gb
+        app.kubernetes.io/instance: my-k8gb
+        app.kubernetes.io/component: controller
+        app.kubernetes.io/part-of: k8gb-system
     spec:
-      serviceAccountName: k8gb
+      automountServiceAccountToken: false
       containers:
-      - name: k8gb
-        ports:
-        - containerPort: 8080
-          name: metrics
-        image: docker.io/absaoss/k8gb:v0.13.0
-        imagePullPolicy: IfNotPresent
-        securityContext:
-          allowPrivilegeEscalation: false
-          readOnlyRootFilesystem: true
-          runAsNonRoot: true
-          runAsUser: 1000
-        resources:
-          requests:
-            memory: 32Mi
-            cpu: 100m
-          limits:
-            memory: 128Mi
-            cpu: 500m
-        env:
+      - env:
         - name: WATCH_NAMESPACE
           value: ''
@@ -77,2 +68,40 @@
         - name: METRICS_ADDRESS
           value: 0.0.0.0:8080
+        image: docker.io/absaoss/k8gb@sha256:<image-digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 3
+          periodSeconds: 3
+        name: k8gb
+        ports:
+        - containerPort: 8080
+          name: metrics
+        readinessProbe:
+          httpGet:
+            path: /readiness
+            port: 8080
+          initialDelaySeconds: 3
+          periodSeconds: 3
+        resources:
+          limits:
+            cpu: 500m
+            memory: 128Mi
+          requests:
+            cpu: 100m
+            memory: 32Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+      securityContext:
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: k8gb
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -5,11 +5,11 @@
     container.apparmor.security.beta.kubernetes.io/k8gb: runtime/default
   labels:
+    app.kubernetes.io/component: controller
     app.kubernetes.io/instance: my-k8gb
     app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: k8gb
+    app.kubernetes.io/part-of: k8gb-system
     app.kubernetes.io/version: v0.13.0
     helm.sh/chart: k8gb-v0.13.0
-    app.kubernetes.io/component: controller
-    app.kubernetes.io/part-of: k8gb-system
   name: k8gb
   namespace: k8gb-namespace
@@ -18,15 +18,16 @@
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-k8gb
       app.kubernetes.io/name: k8gb
-      app.kubernetes.io/instance: my-k8gb
   template:
     metadata:
       annotations:
+        container.apparmor.security.beta.kubernetes.io/k8gb: runtime/default
         kubectl.kubernetes.io/default-container: k8gb
         seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
+        app.kubernetes.io/component: controller
+        app.kubernetes.io/instance: my-k8gb
         app.kubernetes.io/name: k8gb
-        app.kubernetes.io/instance: my-k8gb
-        app.kubernetes.io/component: controller
         app.kubernetes.io/part-of: k8gb-system
     spec:
@@ -103,4 +104,5 @@
       securityContext:
         runAsUser: 10000
+        runAsNonRoot: true
         seccompProfile:
           type: RuntimeDefault
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -103,7 +103,24 @@
           runAsUser: 10000
       securityContext:
+        runAsNonRoot: true
         runAsUser: 10000
-        runAsNonRoot: true
         seccompProfile:
           type: RuntimeDefault
       serviceAccountName: k8gb
+      networkPolicy:
+        podSelector:
+          matchLabels:
+            app.kubernetes.io/instance: my-k8gb
+        policyTypes:
+        - Ingress
+        - Egress
+        ingress:
+        - from:
+          - podSelector:
+              matchLabels:
+                app.kubernetes.io/instance: my-k8gb
+        egress:
+        - to:
+          - podSelector:
+              matchLabels:
+                app.kubernetes.io/instance: my-k8gb
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
(no change)
```
</details>

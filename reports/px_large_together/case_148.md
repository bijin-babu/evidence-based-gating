# case_148 · Deployment `my-dask-scheduler`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 20 | 1 |
| kics | 21 | 3 |
| kubescape | 23 | 7 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 64 | checkov 20, kics 21, kubescape 23 | False |
| 1 | 14 | checkov 2, kics 5, kubescape 7 | True |
| 2 | 12 | checkov 1, kics 4, kubescape 7 | True |
| 3 | 11 | checkov 1, kics 3, kubescape 7 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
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
@@ -2,11 +2,12 @@
 kind: Deployment
 metadata:
-  name: my-dask-scheduler
   labels:
     app: dask
+    chart: dask-2024.1.1
+    component: scheduler
     heritage: Helm
     release: my-dask
-    chart: dask-2024.1.1
-    component: scheduler
+  name: my-dask-scheduler
+  namespace: my-namespace
 spec:
   replicas: 1
@@ -14,24 +15,60 @@
     matchLabels:
       app: dask
+      component: scheduler
       release: my-dask
-      component: scheduler
   strategy:
     type: RollingUpdate
   template:
     metadata:
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
+        container.apparmor.security.beta.kubernetes.io/my-dask-scheduler: runtime/default
       labels:
         app: dask
+        component: scheduler
         release: my-dask
-        component: scheduler
     spec:
+      automountServiceAccountToken: false
       containers:
-      - name: my-dask-scheduler
-        image: ghcr.io/dask/dask:2024.1.0
-        imagePullPolicy: IfNotPresent
-        args:
+      - args:
         - dask-scheduler
         - --port=8786
         - --dashboard-address=:8787
+        image: ghcr.io/dask/dask@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8786
+          initialDelaySeconds: 15
+          periodSeconds: 20
+        name: my-dask-scheduler
         ports:
         - containerPort: 8786
         - containerPort: 8787
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8786
+          initialDelaySeconds: 5
+          periodSeconds: 10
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
+          runAsUser: 10000
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,11 +2,12 @@
 kind: Deployment
 metadata:
-  name: my-dask-scheduler
   labels:
     app: dask
+    chart: dask-2024.1.1
+    component: scheduler
     heritage: Helm
     release: my-dask
-    chart: dask-2024.1.1
-    component: scheduler
+  name: my-dask-scheduler
+  namespace: my-namespace
 spec:
   replicas: 1
@@ -14,6 +15,6 @@
     matchLabels:
       app: dask
+      component: scheduler
       release: my-dask
-      component: scheduler
   strategy:
     type: RollingUpdate
@@ -22,16 +23,51 @@
       labels:
         app: dask
+        component: scheduler
         release: my-dask
-        component: scheduler
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
+      automountServiceAccountToken: false
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 1000
+        seccompProfile:
+          type: RuntimeDefault
       containers:
-      - name: my-dask-scheduler
-        image: ghcr.io/dask/dask:2024.1.0
-        imagePullPolicy: IfNotPresent
-        args:
+      - args:
         - dask-scheduler
         - --port=8786
         - --dashboard-address=:8787
+        image: ghcr.io/dask/dask@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        name: my-dask-scheduler
         ports:
         - containerPort: 8786
         - containerPort: 8787
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
+        resources:
+          requests:
+            cpu: 100m
+            memory: 256Mi
+          limits:
+            cpu: 500m
+            memory: 512Mi
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8786
+          initialDelaySeconds: 5
+          periodSeconds: 10
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8786
+          initialDelaySeconds: 15
+          periodSeconds: 20
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -21,17 +21,12 @@
   template:
     metadata:
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app: dask
         component: scheduler
         release: my-dask
-      annotations:
-        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       automountServiceAccountToken: false
-      securityContext:
-        runAsNonRoot: true
-        runAsUser: 1000
-        seccompProfile:
-          type: RuntimeDefault
       containers:
       - args:
@@ -41,8 +36,27 @@
         image: ghcr.io/dask/dask@sha256:<IMAGE_DIGEST>
         imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8786
+          initialDelaySeconds: 15
+          periodSeconds: 20
         name: my-dask-scheduler
         ports:
         - containerPort: 8786
         - containerPort: 8787
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8786
+          initialDelaySeconds: 5
+          periodSeconds: 10
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 100m
+            memory: 256Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -52,22 +66,8 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1000
-        resources:
-          requests:
-            cpu: 100m
-            memory: 256Mi
-          limits:
-            cpu: 500m
-            memory: 512Mi
-        readinessProbe:
-          httpGet:
-            path: /healthz
-            port: 8786
-          initialDelaySeconds: 5
-          periodSeconds: 10
-        livenessProbe:
-          httpGet:
-            path: /healthz
-            port: 8786
-          initialDelaySeconds: 15
-          periodSeconds: 20
+          runAsUser: 10000
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -23,4 +23,5 @@
       annotations:
         seccomp.security.alpha.kubernetes.io/pod: runtime/default
+        container.apparmor.security.beta.kubernetes.io/my-dask-scheduler: runtime/default
       labels:
         app: dask
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -22,6 +22,6 @@
     metadata:
       annotations:
+        container.apparmor.security.beta.kubernetes.io/my-dask-scheduler: runtime/default
         seccomp.security.alpha.kubernetes.io/pod: runtime/default
-        container.apparmor.security.beta.kubernetes.io/my-dask-scheduler: runtime/default
       labels:
         app: dask
```
</details>

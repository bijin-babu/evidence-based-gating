# case_148 · Deployment `my-dask-scheduler`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 20 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 20 | checkov 20 | False |
| 1 | 2 | checkov 2 | True |
| 2 | 1 | checkov 1 | True |
| 3 | 1 | checkov 1 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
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
@@ -14,6 +15,6 @@
     matchLabels:
       app: dask
+      component: scheduler
       release: my-dask
-      component: scheduler
   strategy:
     type: RollingUpdate
@@ -22,16 +23,48 @@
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
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        name: my-dask-scheduler
         ports:
         - containerPort: 8786
         - containerPort: 8787
+        readinessProbe:
+          httpGet:
+            path: /readiness
+            port: 8786
+          initialDelaySeconds: 30
+          periodSeconds: 10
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
+          runAsUser: 10001
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10001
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
@@ -22,16 +23,47 @@
       labels:
         app: dask
+        component: scheduler
         release: my-dask
-        component: scheduler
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
+          readOnlyRootFilesystem: true
+          capabilities:
+            drop:
+            - ALL
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8786
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        readinessProbe:
+          httpGet:
+            path: /readiness
+            port: 8786
+          initialDelaySeconds: 30
+          periodSeconds: 10
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -27,9 +27,4 @@
     spec:
       automountServiceAccountToken: false
-      securityContext:
-        runAsNonRoot: true
-        runAsUser: 1000
-        seccompProfile:
-          type: RuntimeDefault
       containers:
       - args:
@@ -39,14 +34,20 @@
         image: ghcr.io/dask/dask@sha256:<IMAGE_DIGEST>
         imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8786
+          initialDelaySeconds: 30
+          periodSeconds: 10
         name: my-dask-scheduler
         ports:
         - containerPort: 8786
         - containerPort: 8787
-        securityContext:
-          allowPrivilegeEscalation: false
-          readOnlyRootFilesystem: true
-          capabilities:
-            drop:
-            - ALL
+        readinessProbe:
+          httpGet:
+            path: /readiness
+            port: 8786
+          initialDelaySeconds: 30
+          periodSeconds: 10
         resources:
           limits:
@@ -56,14 +57,14 @@
             cpu: 250m
             memory: 256Mi
-        livenessProbe:
-          httpGet:
-            path: /healthz
-            port: 8786
-          initialDelaySeconds: 30
-          periodSeconds: 10
-        readinessProbe:
-          httpGet:
-            path: /readiness
-            port: 8786
-          initialDelaySeconds: 30
-          periodSeconds: 10
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsUser: 10001
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>

# case_148 · Deployment `my-dask-scheduler`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 changed outside security settings: $.spec.template.spec.+ networkPolicy<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 20 | 1 |
| kics | 21 | 4 |
| kubescape | 23 | 7 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 64 | checkov 20, kics 21, kubescape 23 | False |
| 1 | 14 | checkov 2, kics 5, kubescape 7 | True |
| 2 | 12 | checkov 1, kics 4, kubescape 7 | True |
| 3 | 12 | checkov 1, kics 4, kubescape 7 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations` | security setting |
| `$.metadata.labels.app.kubernetes.io/component` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/instance` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/managed-by` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/name` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/part-of` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/version` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.spec.+ networkPolicy` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.hostIPC` | security setting |
| `$.spec.template.spec.hostNetwork` | security setting |
| `$.spec.template.spec.hostPID` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,11 +2,20 @@
 kind: Deployment
 metadata:
-  name: my-dask-scheduler
+  annotations:
+    container.apparmor.security.beta.kubernetes.io/my-dask-scheduler: runtime/default
   labels:
     app: dask
+    app.kubernetes.io/component: scheduler
+    app.kubernetes.io/instance: my-dask
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: dask
+    app.kubernetes.io/part-of: dask
+    app.kubernetes.io/version: 2024.1.1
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
@@ -14,6 +23,6 @@
     matchLabels:
       app: dask
+      component: scheduler
       release: my-dask
-      component: scheduler
   strategy:
     type: RollingUpdate
@@ -22,16 +31,74 @@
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
+        image: ghcr.io/dask/dask@sha256:<image-digest>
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
+            memory: 1Gi
+          requests:
+            cpu: 250m
+            memory: 512Mi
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
+        runAsNonRoot: true
+        runAsUser: 10001
+        seLinuxOptions:
+          level: s0
+          role: system_r
+          type: spc_t
+          user: system_u
+        seccompProfile:
+          type: RuntimeDefault
+      + networkPolicy:
+        podSelector:
+          matchLabels:
+            app: dask
+        policyTypes:
+        - Ingress
+        - Egress
+        ingress:
+        - from:
+          - podSelector:
+              matchLabels:
+                app: dask
+        egress:
+        - to:
+          - podSelector:
+              matchLabels:
+                app: dask
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,11 +2,18 @@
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
+    app.kubernetes.io/name: dask
+    app.kubernetes.io/instance: my-dask
+    app.kubernetes.io/version: 2024.1.1
+    app.kubernetes.io/component: scheduler
+    app.kubernetes.io/part-of: dask
+    app.kubernetes.io/managed-by: Helm
+  name: my-dask-scheduler
+  namespace: my-namespace
 spec:
   replicas: 1
@@ -14,6 +21,6 @@
     matchLabels:
       app: dask
+      component: scheduler
       release: my-dask
-      component: scheduler
   strategy:
     type: RollingUpdate
@@ -22,16 +29,54 @@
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
+        image: ghcr.io/dask/dask@sha256:<image-digest>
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
+            memory: 1Gi
+          requests:
+            cpu: 250m
+            memory: 512Mi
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
+        seLinuxOptions:
+          level: s0
+          role: system_r
+          type: spc_t
+          user: system_u
+        seccompProfile:
+          type: RuntimeDefault
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -2,16 +2,18 @@
 kind: Deployment
 metadata:
+  annotations:
+    container.apparmor.security.beta.kubernetes.io/my-dask-scheduler: runtime/default
   labels:
     app: dask
+    app.kubernetes.io/component: scheduler
+    app.kubernetes.io/instance: my-dask
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: dask
+    app.kubernetes.io/part-of: dask
+    app.kubernetes.io/version: 2024.1.1
     chart: dask-2024.1.1
     component: scheduler
     heritage: Helm
     release: my-dask
-    app.kubernetes.io/name: dask
-    app.kubernetes.io/instance: my-dask
-    app.kubernetes.io/version: 2024.1.1
-    app.kubernetes.io/component: scheduler
-    app.kubernetes.io/part-of: dask
-    app.kubernetes.io/managed-by: Helm
   name: my-dask-scheduler
   namespace: my-namespace
@@ -70,8 +72,8 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10001
       securityContext:
         runAsNonRoot: true
-        runAsUser: 1001
+        runAsUser: 10001
         seLinuxOptions:
           level: s0
@@ -81,2 +83,19 @@
         seccompProfile:
           type: RuntimeDefault
+      + networkPolicy:
+        podSelector:
+          matchLabels:
+            app: dask
+        policyTypes:
+        - Ingress
+        - Egress
+        ingress:
+        - from:
+          - podSelector:
+              matchLabels:
+                app: dask
+        egress:
+        - to:
+          - podSelector:
+              matchLabels:
+                app: dask
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -73,4 +73,7 @@
           runAsNonRoot: true
           runAsUser: 10001
+      hostIPC: false
+      hostNetwork: false
+      hostPID: false
       securityContext:
         runAsNonRoot: true
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -76,4 +76,6 @@
       hostNetwork: false
       hostPID: false
+      nodeSelector:
+        kubernetes.io/os: linux
       securityContext:
         runAsNonRoot: true
@@ -86,19 +88,11 @@
         seccompProfile:
           type: RuntimeDefault
-      + networkPolicy:
-        podSelector:
-          matchLabels:
-            app: dask
-        policyTypes:
-        - Ingress
-        - Egress
-        ingress:
-        - from:
-          - podSelector:
-              matchLabels:
-                app: dask
-        egress:
-        - to:
-          - podSelector:
-              matchLabels:
-                app: dask
+      tolerations:
+      - effect: NoExecute
+        key: node.kubernetes.io/not-ready
+        operator: Exists
+        tolerationSeconds: 300
+      - effect: NoExecute
+        key: node.kubernetes.io/unreachable
+        operator: Exists
+        tolerationSeconds: 300
```
</details>

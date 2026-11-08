# case_145 · Deployment `my-openebs-ndm-operator`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 changed outside security settings: $.spec.strategy.rollingUpdate, $.spec.strategy.type<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 1 |
| kics | 19 | 4 |
| kubescape | 23 | 8 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 60 | checkov 18, kics 19, kubescape 23 | False |
| 1 | 15 | checkov 2, kics 5, kubescape 8 | True |
| 2 | 13 | checkov 1, kics 4, kubescape 8 | True |
| 3 | 13 | checkov 1, kics 4, kubescape 8 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.strategy.rollingUpdate` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.strategy.type` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,51 +2,39 @@
 kind: Deployment
 metadata:
-  name: my-openebs-ndm-operator
   labels:
     app: openebs
     chart: openebs-3.10.0
-    release: my-openebs
+    component: ndm-operator
     heritage: Helm
-    component: ndm-operator
+    name: ndm-operator
     openebs.io/component-name: ndm-operator
     openebs.io/version: 3.10.0
-    name: ndm-operator
+    release: my-openebs
+  name: my-openebs-ndm-operator
+  namespace: openebs
 spec:
   replicas: 1
-  strategy:
-    type: Recreate
-    rollingUpdate: null
   selector:
     matchLabels:
       app: openebs
       release: my-openebs
+  strategy:
+    rollingUpdate:
+      maxSurge: 1
+      maxUnavailable: 0
+    type: RollingUpdate
   template:
     metadata:
       labels:
         app: openebs
-        release: my-openebs
         component: ndm-operator
         name: ndm-operator
         openebs.io/component-name: ndm-operator
         openebs.io/version: 3.10.0
+        release: my-openebs
     spec:
-      serviceAccountName: my-openebs
+      automountServiceAccountToken: false
       containers:
-      - name: my-openebs-ndm-operator
-        image: openebs/node-disk-operator:2.1.0
-        imagePullPolicy: IfNotPresent
-        livenessProbe:
-          httpGet:
-            path: /healthz
-            port: 8585
-          initialDelaySeconds: 15
-          periodSeconds: 20
-        readinessProbe:
-          httpGet:
-            path: /readyz
-            port: 8585
-          initialDelaySeconds: 5
-          periodSeconds: 10
-        env:
+      - env:
         - name: WATCH_NAMESPACE
           valueFrom:
@@ -65,2 +53,39 @@
         - name: CLEANUP_JOB_IMAGE
           value: openebs/linux-utils:3.5.0
+        image: openebs/node-disk-operator@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8585
+          initialDelaySeconds: 15
+          periodSeconds: 20
+        name: my-openebs-ndm-operator
+        readinessProbe:
+          httpGet:
+            path: /readyz
+            port: 8585
+          initialDelaySeconds: 5
+          periodSeconds: 10
+        resources:
+          limits:
+            cpu: 500m
+            memory: 256Mi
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
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+        seLinuxOptions:
+          level: s0
+      serviceAccountName: my-openebs
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,51 +2,38 @@
 kind: Deployment
 metadata:
-  name: my-openebs-ndm-operator
   labels:
     app: openebs
     chart: openebs-3.10.0
-    release: my-openebs
+    component: ndm-operator
     heritage: Helm
-    component: ndm-operator
+    name: ndm-operator
     openebs.io/component-name: ndm-operator
     openebs.io/version: 3.10.0
-    name: ndm-operator
+    release: my-openebs
+  name: my-openebs-ndm-operator
+  namespace: openebs
 spec:
   replicas: 1
-  strategy:
-    type: Recreate
-    rollingUpdate: null
   selector:
     matchLabels:
       app: openebs
       release: my-openebs
+  strategy:
+    rollingUpdate:
+      maxSurge: 1
+      maxUnavailable: 0
+    type: RollingUpdate
   template:
     metadata:
       labels:
         app: openebs
-        release: my-openebs
         component: ndm-operator
         name: ndm-operator
         openebs.io/component-name: ndm-operator
         openebs.io/version: 3.10.0
+        release: my-openebs
     spec:
-      serviceAccountName: my-openebs
       containers:
-      - name: my-openebs-ndm-operator
-        image: openebs/node-disk-operator:2.1.0
-        imagePullPolicy: IfNotPresent
-        livenessProbe:
-          httpGet:
-            path: /healthz
-            port: 8585
-          initialDelaySeconds: 15
-          periodSeconds: 20
-        readinessProbe:
-          httpGet:
-            path: /readyz
-            port: 8585
-          initialDelaySeconds: 5
-          periodSeconds: 10
-        env:
+      - env:
         - name: WATCH_NAMESPACE
           valueFrom:
@@ -65,2 +52,38 @@
         - name: CLEANUP_JOB_IMAGE
           value: openebs/linux-utils:3.5.0
+        image: openebs/node-disk-operator@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8585
+          initialDelaySeconds: 15
+          periodSeconds: 20
+        name: my-openebs-ndm-operator
+        readinessProbe:
+          httpGet:
+            path: /readyz
+            port: 8585
+          initialDelaySeconds: 5
+          periodSeconds: 10
+        resources:
+          requests:
+            cpu: 100m
+            memory: 128Mi
+          limits:
+            cpu: 500m
+            memory: 256Mi
+        securityContext:
+          runAsNonRoot: true
+          runAsUser: 1000
+          capabilities:
+            drop:
+            - ALL
+          allowPrivilegeEscalation: false
+          readOnlyRootFilesystem: true
+      serviceAccountName: my-openebs
+      automountServiceAccountToken: false
+      securityContext:
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -34,4 +34,5 @@
         release: my-openebs
     spec:
+      automountServiceAccountToken: false
       containers:
       - env:
@@ -68,22 +69,21 @@
           periodSeconds: 10
         resources:
+          limits:
+            cpu: 500m
+            memory: 256Mi
           requests:
             cpu: 100m
             memory: 128Mi
-          limits:
-            cpu: 500m
-            memory: 256Mi
         securityContext:
-          runAsNonRoot: true
-          runAsUser: 1000
+          allowPrivilegeEscalation: false
           capabilities:
             drop:
             - ALL
-          allowPrivilegeEscalation: false
           readOnlyRootFilesystem: true
-      serviceAccountName: my-openebs
-      automountServiceAccountToken: false
+          runAsNonRoot: true
+          runAsUser: 10000
       securityContext:
         runAsUser: 10000
         seccompProfile:
           type: RuntimeDefault
+      serviceAccountName: my-openebs
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -87,3 +87,5 @@
         seccompProfile:
           type: RuntimeDefault
+        seLinuxOptions:
+          level: s0
       serviceAccountName: my-openebs
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -85,7 +85,7 @@
       securityContext:
         runAsUser: 10000
+        seLinuxOptions:
+          level: s0
         seccompProfile:
           type: RuntimeDefault
-        seLinuxOptions:
-          level: s0
       serviceAccountName: my-openebs
```
</details>

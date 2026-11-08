# case_014 · Deployment `my-node-feature-discovery-gc`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 changed outside security settings: $.spec.revisionHistoryLimit<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 10 | 1 |
| kics | 13 | 4 |
| kubescape | 17 | 7 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 40 | checkov 10, kics 13, kubescape 17 | False |
| 1 | 13 | checkov 1, kics 4, kubescape 8 | True |
| 2 | 13 | checkov 1, kics 4, kubescape 8 | True |
| 3 | 12 | checkov 1, kics 4, kubescape 7 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.revisionHistoryLimit` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.cpu` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.fsGroup` | security setting |
| `$.spec.template.spec.securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |
| `$.spec.template.spec.securityContext.supplementalGroups` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,35 +2,34 @@
 kind: Deployment
 metadata:
+  labels:
+    app.kubernetes.io/instance: my-node-feature-discovery
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: node-feature-discovery
+    app.kubernetes.io/version: v0.16.4
+    helm.sh/chart: node-feature-discovery-0.16.4
+    role: gc
   name: my-node-feature-discovery-gc
-  namespace: default
-  labels:
-    helm.sh/chart: node-feature-discovery-0.16.4
-    app.kubernetes.io/name: node-feature-discovery
-    app.kubernetes.io/instance: my-node-feature-discovery
-    app.kubernetes.io/version: v0.16.4
-    app.kubernetes.io/managed-by: Helm
-    role: gc
+  namespace: my-namespace
 spec:
   replicas: 1
-  revisionHistoryLimit: null
+  revisionHistoryLimit: 10
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-node-feature-discovery
       app.kubernetes.io/name: node-feature-discovery
-      app.kubernetes.io/instance: my-node-feature-discovery
       role: gc
   template:
     metadata:
       labels:
+        app.kubernetes.io/instance: my-node-feature-discovery
         app.kubernetes.io/name: node-feature-discovery
-        app.kubernetes.io/instance: my-node-feature-discovery
         role: gc
     spec:
-      serviceAccountName: my-node-feature-discovery-gc
-      dnsPolicy: ClusterFirstWithHostNet
-      securityContext: {}
+      automountServiceAccountToken: false
       containers:
-      - name: gc
-        image: registry.k8s.io/nfd/node-feature-discovery:v0.16.4
-        imagePullPolicy: IfNotPresent
+      - args:
+        - -gc-interval=1h
+        command:
+        - nfd-gc
         env:
         - name: NODE_NAME
@@ -38,10 +37,25 @@
             fieldRef:
               fieldPath: spec.nodeName
-        command:
-        - nfd-gc
-        args:
-        - -gc-interval=1h
+        image: registry.k8s.io/nfd/node-feature-discovery@sha256:<image-digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8081
+          initialDelaySeconds: 3
+          periodSeconds: 10
+        name: gc
+        ports:
+        - containerPort: 8081
+          name: metrics
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8081
+          initialDelaySeconds: 3
+          periodSeconds: 10
         resources:
           limits:
+            cpu: 500m
             memory: 1Gi
           requests:
@@ -55,5 +69,14 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-        ports:
-        - name: metrics
-          containerPort: 8081
+          runAsUser: 10001
+      dnsPolicy: ClusterFirstWithHostNet
+      securityContext:
+        seccompProfile:
+          type: RuntimeDefault
+        runAsUser: 10001
+        runAsGroup: 3000
+        runAsNonRoot: true
+        fsGroup: 2000
+        supplementalGroups:
+        - 1001
+      serviceAccountName: my-node-feature-discovery-gc
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,13 +2,13 @@
 kind: Deployment
 metadata:
+  labels:
+    app.kubernetes.io/instance: my-node-feature-discovery
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: node-feature-discovery
+    app.kubernetes.io/version: v0.16.4
+    helm.sh/chart: node-feature-discovery-0.16.4
+    role: gc
   name: my-node-feature-discovery-gc
-  namespace: default
-  labels:
-    helm.sh/chart: node-feature-discovery-0.16.4
-    app.kubernetes.io/name: node-feature-discovery
-    app.kubernetes.io/instance: my-node-feature-discovery
-    app.kubernetes.io/version: v0.16.4
-    app.kubernetes.io/managed-by: Helm
-    role: gc
+  namespace: my-namespace
 spec:
   replicas: 1
@@ -16,21 +16,19 @@
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-node-feature-discovery
       app.kubernetes.io/name: node-feature-discovery
-      app.kubernetes.io/instance: my-node-feature-discovery
       role: gc
   template:
     metadata:
       labels:
+        app.kubernetes.io/instance: my-node-feature-discovery
         app.kubernetes.io/name: node-feature-discovery
-        app.kubernetes.io/instance: my-node-feature-discovery
         role: gc
     spec:
-      serviceAccountName: my-node-feature-discovery-gc
-      dnsPolicy: ClusterFirstWithHostNet
-      securityContext: {}
       containers:
-      - name: gc
-        image: registry.k8s.io/nfd/node-feature-discovery:v0.16.4
-        imagePullPolicy: IfNotPresent
+      - args:
+        - -gc-interval=1h
+        command:
+        - nfd-gc
         env:
         - name: NODE_NAME
@@ -38,10 +36,13 @@
             fieldRef:
               fieldPath: spec.nodeName
-        command:
-        - nfd-gc
-        args:
-        - -gc-interval=1h
+        image: registry.k8s.io/nfd/node-feature-discovery@sha256:<image-digest>
+        imagePullPolicy: Always
+        name: gc
+        ports:
+        - containerPort: 8081
+          name: metrics
         resources:
           limits:
+            cpu: 500m
             memory: 1Gi
           requests:
@@ -55,5 +56,21 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-        ports:
-        - name: metrics
-          containerPort: 8081
+          runAsUser: 10001
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8081
+          initialDelaySeconds: 3
+          periodSeconds: 10
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8081
+          initialDelaySeconds: 3
+          periodSeconds: 10
+      dnsPolicy: ClusterFirstWithHostNet
+      securityContext:
+        seccompProfile:
+          type: RuntimeDefault
+      automountServiceAccountToken: false
+      serviceAccountName: my-node-feature-discovery-gc
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -13,5 +13,5 @@
 spec:
   replicas: 1
-  revisionHistoryLimit: null
+  revisionHistoryLimit: 10
   selector:
     matchLabels:
@@ -26,4 +26,5 @@
         role: gc
     spec:
+      automountServiceAccountToken: false
       containers:
       - args:
@@ -38,8 +39,20 @@
         image: registry.k8s.io/nfd/node-feature-discovery@sha256:<image-digest>
         imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8081
+          initialDelaySeconds: 3
+          periodSeconds: 10
         name: gc
         ports:
         - containerPort: 8081
           name: metrics
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8081
+          initialDelaySeconds: 3
+          periodSeconds: 10
         resources:
           limits:
@@ -57,20 +70,7 @@
           runAsNonRoot: true
           runAsUser: 10001
-        livenessProbe:
-          httpGet:
-            path: /healthz
-            port: 8081
-          initialDelaySeconds: 3
-          periodSeconds: 10
-        readinessProbe:
-          httpGet:
-            path: /healthz
-            port: 8081
-          initialDelaySeconds: 3
-          periodSeconds: 10
       dnsPolicy: ClusterFirstWithHostNet
       securityContext:
         seccompProfile:
           type: RuntimeDefault
-      automountServiceAccountToken: false
       serviceAccountName: my-node-feature-discovery-gc
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -74,3 +74,9 @@
         seccompProfile:
           type: RuntimeDefault
+        runAsUser: 10001
+        runAsGroup: 3000
+        runAsNonRoot: true
+        fsGroup: 2000
+        supplementalGroups:
+        - 1001
       serviceAccountName: my-node-feature-discovery-gc
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -11,4 +11,6 @@
   name: my-node-feature-discovery-gc
   namespace: my-namespace
+  annotations:
+    pod.beta.kubernetes.io/networkpolicy: 'true'
 spec:
   replicas: 1
@@ -72,10 +74,10 @@
       dnsPolicy: ClusterFirstWithHostNet
       securityContext:
+        fsGroup: 2000
+        runAsGroup: 3000
+        runAsNonRoot: true
+        runAsUser: 10001
         seccompProfile:
           type: RuntimeDefault
-        runAsUser: 10001
-        runAsGroup: 3000
-        runAsNonRoot: true
-        fsGroup: 2000
         supplementalGroups:
         - 1001
```
</details>

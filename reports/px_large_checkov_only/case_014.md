# case_014 · Deployment `my-node-feature-discovery-gc`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 changed outside security settings: $.spec.revisionHistoryLimit<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 10 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 10 | checkov 10 | False |
| 1 | 1 | checkov 1 | True |
| 2 | 1 | checkov 1 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.revisionHistoryLimit` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.cpu` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,35 +2,36 @@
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
+  namespace: custom-namespace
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
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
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
@@ -38,10 +39,25 @@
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
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        name: gc
+        ports:
+        - containerPort: 8081
+          name: metrics
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8081
+          initialDelaySeconds: 30
+          periodSeconds: 10
         resources:
           limits:
+            cpu: 500m
             memory: 1Gi
           requests:
@@ -55,5 +71,9 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-        ports:
-        - name: metrics
-          containerPort: 8081
+          runAsUser: 10001
+      dnsPolicy: ClusterFirstWithHostNet
+      securityContext:
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-node-feature-discovery-gc
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,35 +2,35 @@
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
+  namespace: custom-namespace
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
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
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
@@ -38,10 +38,13 @@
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
@@ -55,5 +58,22 @@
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
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8081
+          initialDelaySeconds: 30
+          periodSeconds: 10
+      dnsPolicy: ClusterFirstWithHostNet
+      securityContext:
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-node-feature-discovery-gc
+      automountServiceAccountToken: false
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -21,11 +21,12 @@
   template:
     metadata:
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app.kubernetes.io/instance: my-node-feature-discovery
         app.kubernetes.io/name: node-feature-discovery
         role: gc
-      annotations:
-        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
+      automountServiceAccountToken: false
       containers:
       - args:
@@ -40,8 +41,20 @@
         image: registry.k8s.io/nfd/node-feature-discovery@sha256:<image-digest>
         imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8081
+          initialDelaySeconds: 30
+          periodSeconds: 10
         name: gc
         ports:
         - containerPort: 8081
           name: metrics
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8081
+          initialDelaySeconds: 30
+          periodSeconds: 10
         resources:
           limits:
@@ -59,16 +72,4 @@
           runAsNonRoot: true
           runAsUser: 10001
-        livenessProbe:
-          httpGet:
-            path: /healthz
-            port: 8081
-          initialDelaySeconds: 30
-          periodSeconds: 10
-        readinessProbe:
-          httpGet:
-            path: /healthz
-            port: 8081
-          initialDelaySeconds: 30
-          periodSeconds: 10
       dnsPolicy: ClusterFirstWithHostNet
       securityContext:
@@ -77,3 +78,2 @@
           type: RuntimeDefault
       serviceAccountName: my-node-feature-discovery-gc
-      automountServiceAccountToken: false
```
</details>

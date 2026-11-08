# case_014 · Deployment `my-node-feature-discovery-gc`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 changed outside security settings: $.spec.revisionHistoryLimit<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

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

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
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
+        image: registry.k8s.io/nfd/node-feature-discovery@sha256:abcdef1234567890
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
@@ -55,5 +58,20 @@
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
+          periodSeconds: 3
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8081
+          initialDelaySeconds: 3
+          periodSeconds: 3
+      dnsPolicy: ClusterFirstWithHostNet
+      securityContext:
+        runAsUser: 10001
+      serviceAccountName: my-node-feature-discovery-gc
+      automountServiceAccountToken: false
```

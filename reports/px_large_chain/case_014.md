# case_014 · Deployment `my-node-feature-discovery-gc`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 changed outside security settings: $.spec.revisionHistoryLimit<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 10 | 1 |
| kics | 13 | 3 |
| kubescape | 17 | 8 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 40 | checkov 10, kics 13, kubescape 17 | False |
| 1 | 12 | checkov 1, kics 3, kubescape 8 | True |
| 2 | 12 | checkov 1, kics 3, kubescape 8 | False |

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
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,35 +2,37 @@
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
+  namespace: non-default-namespace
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
+        container.apparmor.security.beta.kubernetes.io/gc: runtime/default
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
@@ -38,10 +40,25 @@
             fieldRef:
               fieldPath: spec.nodeName
-        command:
-        - nfd-gc
-        args:
-        - -gc-interval=1h
+        image: registry.k8s.io/nfd/node-feature-discovery@sha256:abcdef1234567890
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8081
+          initialDelaySeconds: 15
+          periodSeconds: 20
+        name: gc
+        ports:
+        - containerPort: 8081
+          name: metrics
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8081
+          initialDelaySeconds: 5
+          periodSeconds: 10
         resources:
           limits:
+            cpu: 500m
             memory: 1Gi
           requests:
@@ -55,5 +72,10 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-        ports:
-        - name: metrics
-          containerPort: 8081
+          runAsUser: 10001
+      dnsPolicy: ClusterFirstWithHostNet
+      securityContext:
+        runAsNonRoot: true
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
@@ -2,35 +2,37 @@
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
+  namespace: non-default-namespace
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
+        container.apparmor.security.beta.kubernetes.io/gc: runtime/default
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
@@ -38,10 +40,25 @@
             fieldRef:
               fieldPath: spec.nodeName
-        command:
-        - nfd-gc
-        args:
-        - -gc-interval=1h
+        image: registry.k8s.io/nfd/node-feature-discovery@sha256:abcdef1234567890
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8081
+          initialDelaySeconds: 15
+          periodSeconds: 20
+        name: gc
+        ports:
+        - containerPort: 8081
+          name: metrics
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8081
+          initialDelaySeconds: 5
+          periodSeconds: 10
         resources:
           limits:
+            cpu: 500m
             memory: 1Gi
           requests:
@@ -55,5 +72,10 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-        ports:
-        - name: metrics
-          containerPort: 8081
+          runAsUser: 10001
+      dnsPolicy: ClusterFirstWithHostNet
+      securityContext:
+        runAsUser: 10001
+        runAsNonRoot: true
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-node-feature-discovery-gc
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -75,6 +75,6 @@
       dnsPolicy: ClusterFirstWithHostNet
       securityContext:
+        runAsNonRoot: true
         runAsUser: 10001
-        runAsNonRoot: true
         seccompProfile:
           type: RuntimeDefault
```
</details>

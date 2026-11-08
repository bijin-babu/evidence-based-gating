# case_078 · Deployment `jaeger`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 labels changed: $.spec.template.metadata.labels.app.kubernetes.io/name, $.spec.template.metadata.labels.app.kubernetes.io/part-of<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 changed outside security settings: $.spec.template.spec.shareProcessNamespace |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 11 | 1 |
| kics | 12 | 4 |
| kubescape | 21 | 8 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 44 | checkov 11, kics 12, kubescape 21 | False |
| 1 | 13 | checkov 1, kics 4, kubescape 8 | True |
| 2 | 13 | checkov 1, kics 4, kubescape 8 | True |
| 3 | 13 | checkov 1, kics 4, kubescape 8 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.labels.app.kubernetes.io/part-of` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/part-of` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seLinuxOptions` | security setting |
| `$.spec.template.spec.hostIPC` | security setting |
| `$.spec.template.spec.hostNetwork` | security setting |
| `$.spec.template.spec.hostPID` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seLinuxOptions` | security setting |
| `$.spec.template.spec.shareProcessNamespace` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -3,10 +3,10 @@
 metadata:
   labels:
+    app.kubernetes.io/name: jaeger
+    app.kubernetes.io/part-of: linkerd
+    component: jaeger
     linkerd.io/extension: jaeger
-    app.kubernetes.io/name: jaeger
-    app.kubernetes.io/part-of: Linkerd
-    component: jaeger
   name: jaeger
-  namespace: default
+  namespace: monitoring
 spec:
   replicas: 1
@@ -17,21 +17,28 @@
     metadata:
       annotations:
+        cluster-autoscaler.kubernetes.io/safe-to-evict: 'true'
+        config.linkerd.io/proxy-await: enabled
         linkerd.io/inject: enabled
-        config.linkerd.io/proxy-await: enabled
         prometheus.io/path: /metrics
         prometheus.io/port: '14269'
         prometheus.io/scrape: 'true'
-        cluster-autoscaler.kubernetes.io/safe-to-evict: 'true'
       labels:
+        app.kubernetes.io/name: jaeger
+        app.kubernetes.io/part-of: linkerd
+        component: jaeger
         linkerd.io/extension: jaeger
-        component: jaeger
     spec:
-      nodeSelector:
-        kubernetes.io/os: linux
+      automountServiceAccountToken: false
       containers:
       - args:
         - --query.base-path=/jaeger
-        image: jaegertracing/all-in-one:1.31
+        image: jaegertracing/all-in-one@sha256:<IMAGE_DIGEST>
         imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /health
+            port: 14269
+          initialDelaySeconds: 30
+          periodSeconds: 10
         name: jaeger
         ports:
@@ -44,5 +51,17 @@
         - containerPort: 16686
           name: ui
-        resources: null
+        readinessProbe:
+          httpGet:
+            path: /health
+            port: 14269
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -52,10 +71,21 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 2103
+          runAsUser: 10001
+          seLinuxOptions:
+            level: s0
           seccompProfile:
             type: RuntimeDefault
       dnsPolicy: ClusterFirst
+      hostIPC: false
+      hostNetwork: false
+      hostPID: false
+      nodeSelector:
+        kubernetes.io/os: linux
       securityContext:
+        runAsUser: 10001
+        seLinuxOptions:
+          level: s0
         seccompProfile:
           type: RuntimeDefault
       serviceAccountName: jaeger
+      shareProcessNamespace: false
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -3,10 +3,10 @@
 metadata:
   labels:
+    app.kubernetes.io/name: jaeger
+    app.kubernetes.io/part-of: linkerd
+    component: jaeger
     linkerd.io/extension: jaeger
-    app.kubernetes.io/name: jaeger
-    app.kubernetes.io/part-of: Linkerd
-    component: jaeger
   name: jaeger
-  namespace: default
+  namespace: monitoring
 spec:
   replicas: 1
@@ -17,21 +17,28 @@
     metadata:
       annotations:
+        cluster-autoscaler.kubernetes.io/safe-to-evict: 'true'
+        config.linkerd.io/proxy-await: enabled
         linkerd.io/inject: enabled
-        config.linkerd.io/proxy-await: enabled
         prometheus.io/path: /metrics
         prometheus.io/port: '14269'
         prometheus.io/scrape: 'true'
-        cluster-autoscaler.kubernetes.io/safe-to-evict: 'true'
       labels:
+        app.kubernetes.io/name: jaeger
+        app.kubernetes.io/part-of: linkerd
+        component: jaeger
         linkerd.io/extension: jaeger
-        component: jaeger
     spec:
-      nodeSelector:
-        kubernetes.io/os: linux
+      automountServiceAccountToken: false
       containers:
       - args:
         - --query.base-path=/jaeger
-        image: jaegertracing/all-in-one:1.31
+        image: jaegertracing/all-in-one@sha256:<IMAGE_DIGEST>
         imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /health
+            port: 14269
+          initialDelaySeconds: 30
+          periodSeconds: 10
         name: jaeger
         ports:
@@ -44,5 +51,17 @@
         - containerPort: 16686
           name: ui
-        resources: null
+        readinessProbe:
+          httpGet:
+            path: /health
+            port: 14269
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -52,9 +71,16 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 2103
+          runAsUser: 10001
+          seLinuxOptions:
+            level: sandbox
           seccompProfile:
             type: RuntimeDefault
       dnsPolicy: ClusterFirst
+      nodeSelector:
+        kubernetes.io/os: linux
       securityContext:
+        runAsUser: 10001
+        seLinuxOptions:
+          level: sandbox
         seccompProfile:
           type: RuntimeDefault
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -77,4 +77,7 @@
             type: RuntimeDefault
       dnsPolicy: ClusterFirst
+      hostIPC: false
+      hostNetwork: false
+      hostPID: false
       nodeSelector:
         kubernetes.io/os: linux
@@ -86,2 +89,3 @@
           type: RuntimeDefault
       serviceAccountName: jaeger
+      shareProcessNamespace: false
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -73,5 +73,5 @@
           runAsUser: 10001
           seLinuxOptions:
-            level: sandbox
+            level: s0
           seccompProfile:
             type: RuntimeDefault
@@ -85,5 +85,5 @@
         runAsUser: 10001
         seLinuxOptions:
-          level: sandbox
+          level: s0
         seccompProfile:
           type: RuntimeDefault
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
(no change)
```
</details>

# case_040 · StatefulSet `my-loki-stack`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 labels changed: $.spec.template.metadata.labels.app.kubernetes.io/component, $.spec.template.metadata.labels.app.kubernetes.io/instance (+5 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 11 | 1 |
| kics | 17 | 5 |
| kubescape | 20 | 6 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 48 | checkov 11, kics 17, kubescape 20 | False |
| 1 | 13 | checkov 1, kics 5, kubescape 7 | True |
| 2 | 12 | checkov 1, kics 5, kubescape 6 | True |
| 3 | 12 | checkov 1, kics 5, kubescape 6 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations.container.apparmor.security.beta.kubernetes.io/loki` | security setting |
| `$.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.metadata.labels.app.kubernetes.io/component` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/instance` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/managed-by` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/name` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/part-of` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/version` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/component` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/instance` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/managed-by` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/part-of` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/version` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,12 +2,20 @@
 kind: StatefulSet
 metadata:
-  name: my-loki-stack
-  namespace: default
+  annotations:
+    container.apparmor.security.beta.kubernetes.io/loki: runtime/default
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
   labels:
     app: loki
+    app.kubernetes.io/component: logging
+    app.kubernetes.io/instance: my-loki-stack
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: loki
+    app.kubernetes.io/part-of: loki-stack
+    app.kubernetes.io/version: 2.16.0
     chart: loki-2.16.0
+    heritage: Helm
     release: my-loki-stack
-    heritage: Helm
-  annotations: {}
+  name: my-loki-stack
+  namespace: monitoring
 spec:
   podManagementPolicy: OrderedReady
@@ -18,18 +26,72 @@
       release: my-loki-stack
   serviceName: my-loki-stack-headless
-  updateStrategy:
-    type: RollingUpdate
   template:
     metadata:
-      labels:
-        app: loki
-        name: my-loki-stack
-        release: my-loki-stack
       annotations:
         checksum/config: 846ca23f5375f90c4a81a247e8520e0f803feaa29f5055c2d5e846f6e170abab
         prometheus.io/port: http-metrics
         prometheus.io/scrape: 'true'
+      labels:
+        app: loki
+        app.kubernetes.io/component: logging
+        app.kubernetes.io/instance: my-loki-stack
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: loki
+        app.kubernetes.io/part-of: loki-stack
+        app.kubernetes.io/version: 2.16.0
+        release: my-loki-stack
     spec:
-      serviceAccountName: my-loki-stack
+      affinity: {}
+      automountServiceAccountToken: false
+      containers:
+      - args:
+        - -config.file=/etc/loki/loki.yaml
+        env: null
+        image: grafana/loki@sha256:a3d9c2c2dca361a9f2d021a19d689121b5b3c589b944d3b96f42d69c5b8b13b4
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /ready
+            port: http-metrics
+          initialDelaySeconds: 45
+        name: loki
+        ports:
+        - containerPort: 3100
+          name: http-metrics
+          protocol: TCP
+        - containerPort: 9095
+          name: grpc
+          protocol: TCP
+        - containerPort: 7946
+          name: memberlist-port
+          protocol: TCP
+        readinessProbe:
+          httpGet:
+            path: /ready
+            port: http-metrics
+          initialDelaySeconds: 45
+        resources:
+          limits:
+            cpu: 500m
+            memory: 1Gi
+          requests:
+            cpu: 100m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+        volumeMounts:
+        - mountPath: /tmp
+          name: tmp
+        - mountPath: /etc/loki
+          name: config
+        - mountPath: /data
+          name: storage
+          subPath: null
+      initContainers: []
+      nodeSelector: {}
       securityContext:
         fsGroup: 10001
@@ -37,53 +99,17 @@
         runAsNonRoot: true
         runAsUser: 10001
-      initContainers: []
-      containers:
-      - name: loki
-        image: grafana/loki:2.6.1
-        imagePullPolicy: IfNotPresent
-        args:
-        - -config.file=/etc/loki/loki.yaml
-        volumeMounts:
-        - name: tmp
-          mountPath: /tmp
-        - name: config
-          mountPath: /etc/loki
-        - name: storage
-          mountPath: /data
-          subPath: null
-        ports:
-        - name: http-metrics
-          containerPort: 3100
-          protocol: TCP
-        - name: grpc
-          containerPort: 9095
-          protocol: TCP
-        - name: memberlist-port
-          containerPort: 7946
-          protocol: TCP
-        livenessProbe:
-          httpGet:
-            path: /ready
-            port: http-metrics
-          initialDelaySeconds: 45
-        readinessProbe:
-          httpGet:
-            path: /ready
-            port: http-metrics
-          initialDelaySeconds: 45
-        resources: {}
-        securityContext:
-          readOnlyRootFilesystem: true
-        env: null
-      nodeSelector: {}
-      affinity: {}
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-loki-stack
+      terminationGracePeriodSeconds: 4800
       tolerations: []
-      terminationGracePeriodSeconds: 4800
       volumes:
-      - name: tmp
-        emptyDir: {}
+      - emptyDir: {}
+        name: tmp
       - name: config
         secret:
           secretName: my-loki-stack
-      - name: storage
-        emptyDir: {}
+      - emptyDir: {}
+        name: storage
+  updateStrategy:
+    type: RollingUpdate
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,12 +2,13 @@
 kind: StatefulSet
 metadata:
-  name: my-loki-stack
-  namespace: default
+  annotations:
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
   labels:
     app: loki
     chart: loki-2.16.0
+    heritage: Helm
     release: my-loki-stack
-    heritage: Helm
-  annotations: {}
+  name: my-loki-stack
+  namespace: monitoring
 spec:
   podManagementPolicy: OrderedReady
@@ -18,18 +19,73 @@
       release: my-loki-stack
   serviceName: my-loki-stack-headless
-  updateStrategy:
-    type: RollingUpdate
   template:
     metadata:
+      annotations:
+        checksum/config: 846ca23f5375f90c4a81a247e8520e0f803feaa29f5055c2d5e846f6e170abab
+        prometheus.io/port: http-metrics
+        prometheus.io/scrape: 'true'
       labels:
         app: loki
         name: my-loki-stack
         release: my-loki-stack
-      annotations:
-        checksum/config: 846ca23f5375f90c4a81a247e8520e0f803feaa29f5055c2d5e846f6e170abab
-        prometheus.io/port: http-metrics
-        prometheus.io/scrape: 'true'
+        app.kubernetes.io/name: loki
+        app.kubernetes.io/instance: my-loki-stack
+        app.kubernetes.io/version: 2.16.0
+        app.kubernetes.io/component: logging
+        app.kubernetes.io/part-of: loki-stack
+        app.kubernetes.io/managed-by: Helm
     spec:
-      serviceAccountName: my-loki-stack
+      affinity: {}
+      automountServiceAccountToken: false
+      containers:
+      - args:
+        - -config.file=/etc/loki/loki.yaml
+        env: null
+        image: grafana/loki@sha256:a3d9c2c2dca361a9f2d021a19d689121b5b3c589b944d3b96f42d69c5b8b13b4
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /ready
+            port: http-metrics
+          initialDelaySeconds: 45
+        name: loki
+        ports:
+        - containerPort: 3100
+          name: http-metrics
+          protocol: TCP
+        - containerPort: 9095
+          name: grpc
+          protocol: TCP
+        - containerPort: 7946
+          name: memberlist-port
+          protocol: TCP
+        readinessProbe:
+          httpGet:
+            path: /ready
+            port: http-metrics
+          initialDelaySeconds: 45
+        resources:
+          limits:
+            cpu: 500m
+            memory: 1Gi
+          requests:
+            cpu: 100m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+        volumeMounts:
+        - mountPath: /tmp
+          name: tmp
+        - mountPath: /etc/loki
+          name: config
+        - mountPath: /data
+          name: storage
+          subPath: null
+      initContainers: []
+      nodeSelector: {}
       securityContext:
         fsGroup: 10001
@@ -37,53 +93,17 @@
         runAsNonRoot: true
         runAsUser: 10001
-      initContainers: []
-      containers:
-      - name: loki
-        image: grafana/loki:2.6.1
-        imagePullPolicy: IfNotPresent
-        args:
-        - -config.file=/etc/loki/loki.yaml
-        volumeMounts:
-        - name: tmp
-          mountPath: /tmp
-        - name: config
-          mountPath: /etc/loki
-        - name: storage
-          mountPath: /data
-          subPath: null
-        ports:
-        - name: http-metrics
-          containerPort: 3100
-          protocol: TCP
-        - name: grpc
-          containerPort: 9095
-          protocol: TCP
-        - name: memberlist-port
-          containerPort: 7946
-          protocol: TCP
-        livenessProbe:
-          httpGet:
-            path: /ready
-            port: http-metrics
-          initialDelaySeconds: 45
-        readinessProbe:
-          httpGet:
-            path: /ready
-            port: http-metrics
-          initialDelaySeconds: 45
-        resources: {}
-        securityContext:
-          readOnlyRootFilesystem: true
-        env: null
-      nodeSelector: {}
-      affinity: {}
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-loki-stack
+      terminationGracePeriodSeconds: 4800
       tolerations: []
-      terminationGracePeriodSeconds: 4800
       volumes:
-      - name: tmp
-        emptyDir: {}
+      - emptyDir: {}
+        name: tmp
       - name: config
         secret:
           secretName: my-loki-stack
-      - name: storage
-        emptyDir: {}
+      - emptyDir: {}
+        name: storage
+  updateStrategy:
+    type: RollingUpdate
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -3,4 +3,5 @@
 metadata:
   annotations:
+    container.apparmor.security.beta.kubernetes.io/loki: runtime/default
     seccomp.security.alpha.kubernetes.io/pod: runtime/default
   labels:
@@ -9,4 +10,10 @@
     heritage: Helm
     release: my-loki-stack
+    app.kubernetes.io/name: loki
+    app.kubernetes.io/instance: my-loki-stack
+    app.kubernetes.io/version: 2.16.0
+    app.kubernetes.io/part-of: loki-stack
+    app.kubernetes.io/component: logging
+    app.kubernetes.io/managed-by: Helm
   name: my-loki-stack
   namespace: monitoring
@@ -27,12 +34,11 @@
       labels:
         app: loki
-        name: my-loki-stack
+        app.kubernetes.io/component: logging
+        app.kubernetes.io/instance: my-loki-stack
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: loki
+        app.kubernetes.io/part-of: loki-stack
+        app.kubernetes.io/version: 2.16.0
         release: my-loki-stack
-        app.kubernetes.io/name: loki
-        app.kubernetes.io/instance: my-loki-stack
-        app.kubernetes.io/version: 2.16.0
-        app.kubernetes.io/component: logging
-        app.kubernetes.io/part-of: loki-stack
-        app.kubernetes.io/managed-by: Helm
     spec:
       affinity: {}
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -7,13 +7,13 @@
   labels:
     app: loki
+    app.kubernetes.io/component: logging
+    app.kubernetes.io/instance: my-loki-stack
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: loki
+    app.kubernetes.io/part-of: loki-stack
+    app.kubernetes.io/version: 2.16.0
     chart: loki-2.16.0
     heritage: Helm
     release: my-loki-stack
-    app.kubernetes.io/name: loki
-    app.kubernetes.io/instance: my-loki-stack
-    app.kubernetes.io/version: 2.16.0
-    app.kubernetes.io/part-of: loki-stack
-    app.kubernetes.io/component: logging
-    app.kubernetes.io/managed-by: Helm
   name: my-loki-stack
   namespace: monitoring
```
</details>

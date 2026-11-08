# case_040 · StatefulSet `my-loki-stack`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 11 | 1 |
| kics | 17 | 5 |
| kubescape | 20 | 7 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 48 | checkov 11, kics 17, kubescape 20 | False |
| 1 | 17 | checkov 2, kics 6, kubescape 9 | True |
| 2 | 13 | checkov 1, kics 5, kubescape 7 | True |
| 3 | 13 | checkov 1, kics 5, kubescape 7 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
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
+  namespace: loki-namespace
 spec:
   podManagementPolicy: OrderedReady
@@ -18,18 +19,67 @@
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
     spec:
-      serviceAccountName: my-loki-stack
+      affinity: {}
+      automountServiceAccountToken: false
+      containers:
+      - args:
+        - -config.file=/etc/loki/loki.yaml
+        env: null
+        image: grafana/loki@sha256:<digest>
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
+            cpu: 200m
+            memory: 512Mi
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
@@ -37,53 +87,17 @@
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
+  namespace: loki-namespace
 spec:
   podManagementPolicy: OrderedReady
@@ -18,18 +19,66 @@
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
     spec:
-      serviceAccountName: my-loki-stack
+      affinity: {}
+      containers:
+      - args:
+        - -config.file=/etc/loki/loki.yaml
+        env: null
+        image: grafana/loki@sha256:<digest>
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
+            cpu: 200m
+            memory: 512Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          readOnlyRootFilesystem: true
+          capabilities:
+            drop:
+            - ALL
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
@@ -37,53 +86,17 @@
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
@@ -67,8 +67,8 @@
         securityContext:
           allowPrivilegeEscalation: false
-          readOnlyRootFilesystem: true
           capabilities:
             drop:
             - ALL
+          readOnlyRootFilesystem: true
         volumeMounts:
         - mountPath: /tmp
@@ -88,4 +88,5 @@
         seccompProfile:
           type: RuntimeDefault
+      automountServiceAccountToken: false
       serviceAccountName: my-loki-stack
       terminationGracePeriodSeconds: 4800
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -31,4 +31,5 @@
     spec:
       affinity: {}
+      automountServiceAccountToken: false
       containers:
       - args:
@@ -88,5 +89,4 @@
         seccompProfile:
           type: RuntimeDefault
-      automountServiceAccountToken: false
       serviceAccountName: my-loki-stack
       terminationGracePeriodSeconds: 4800
```
</details>

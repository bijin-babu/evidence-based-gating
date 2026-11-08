# case_040 · StatefulSet `my-loki-stack`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 changed outside security settings: $.spec.template.updateStrategy, $.spec.updateStrategy<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.updateStrategy` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.updateStrategy` | ⚠️ **not a security setting – blocks gate v2** |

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
@@ -18,18 +19,63 @@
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
+        image: grafana/loki@sha256:e8e59b374193a3547675e161f4b52f6e97707df9a55b364c68f4269e37f905c5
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
@@ -37,53 +83,15 @@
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
+    updateStrategy:
+      type: RollingUpdate
```

# case_101 · Deployment `my-lgtm-distributed-tempo-querier`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.fsGroup` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,14 +2,14 @@
 kind: Deployment
 metadata:
-  name: my-lgtm-distributed-tempo-querier
-  namespace: default
   labels:
-    helm.sh/chart: tempo-1.13.2
+    app.kubernetes.io/component: querier
+    app.kubernetes.io/instance: my-lgtm-distributed
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: tempo
-    app.kubernetes.io/instance: my-lgtm-distributed
-    app.kubernetes.io/component: querier
     app.kubernetes.io/part-of: memberlist
     app.kubernetes.io/version: 2.5.0
-    app.kubernetes.io/managed-by: Helm
+    helm.sh/chart: tempo-1.13.2
+  name: my-lgtm-distributed-tempo-querier
+  namespace: tempo-namespace
 spec:
   minReadySeconds: 10
@@ -18,7 +18,7 @@
   selector:
     matchLabels:
+      app.kubernetes.io/component: querier
+      app.kubernetes.io/instance: my-lgtm-distributed
       app.kubernetes.io/name: tempo
-      app.kubernetes.io/instance: my-lgtm-distributed
-      app.kubernetes.io/component: querier
   strategy:
     rollingUpdate:
@@ -27,19 +27,34 @@
   template:
     metadata:
-      labels:
-        helm.sh/chart: tempo-1.13.2
-        app.kubernetes.io/name: tempo
-        app.kubernetes.io/instance: my-lgtm-distributed
-        app.kubernetes.io/version: 2.5.0
-        app.kubernetes.io/managed-by: Helm
-        app.kubernetes.io/component: querier
-        app.kubernetes.io/part-of: memberlist
       annotations:
         checksum/config: 5937d3fd0d51b0563bdd04e7b50efd339667159366c569ee5eee86a433d9b6fa
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
+      labels:
+        app.kubernetes.io/component: querier
+        app.kubernetes.io/instance: my-lgtm-distributed
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: tempo
+        app.kubernetes.io/part-of: memberlist
+        app.kubernetes.io/version: 2.5.0
+        helm.sh/chart: tempo-1.13.2
     spec:
-      serviceAccountName: my-lgtm-distributed-tempo
-      securityContext:
-        fsGroup: 1000
-      enableServiceLinks: false
+      affinity:
+        podAntiAffinity:
+          preferredDuringSchedulingIgnoredDuringExecution:
+          - podAffinityTerm:
+              labelSelector:
+                matchLabels:
+                  app.kubernetes.io/component: querier
+                  app.kubernetes.io/instance: my-lgtm-distributed
+                  app.kubernetes.io/name: tempo
+              topologyKey: topology.kubernetes.io/zone
+            weight: 100
+          requiredDuringSchedulingIgnoredDuringExecution:
+          - labelSelector:
+              matchLabels:
+                app.kubernetes.io/component: querier
+                app.kubernetes.io/instance: my-lgtm-distributed
+                app.kubernetes.io/name: tempo
+            topologyKey: kubernetes.io/hostname
       containers:
       - args:
@@ -47,6 +62,6 @@
         - -config.file=/conf/tempo.yaml
         - -mem-ballast-size-mbs=1024
-        image: docker.io/grafana/tempo:2.5.0
-        imagePullPolicy: IfNotPresent
+        image: docker.io/grafana/tempo:2.5.0@sha256:<image-digest>
+        imagePullPolicy: Always
         name: querier
         ports:
@@ -56,5 +71,23 @@
         - containerPort: 3100
           name: http-metrics
-        resources: {}
+        readinessProbe:
+          httpGet:
+            path: /ready
+            port: http-metrics
+          initialDelaySeconds: 30
+          timeoutSeconds: 1
+        livenessProbe:
+          httpGet:
+            path: /live
+            port: http-metrics
+          initialDelaySeconds: 30
+          timeoutSeconds: 1
+        resources:
+          limits:
+            cpu: 500m
+            memory: 1Gi
+          requests:
+            cpu: 250m
+            memory: 512Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -63,13 +96,7 @@
             - ALL
           readOnlyRootFilesystem: true
-          runAsGroup: 1000
+          runAsGroup: 10000
           runAsNonRoot: true
-          runAsUser: 1000
-        readinessProbe:
-          httpGet:
-            path: /ready
-            port: http-metrics
-          initialDelaySeconds: 30
-          timeoutSeconds: 1
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /conf
@@ -79,45 +106,33 @@
         - mountPath: /var/tempo
           name: tempo-querier-store
+      enableServiceLinks: false
+      securityContext:
+        fsGroup: 10000
+        runAsUser: 10000
+      serviceAccountName: my-lgtm-distributed-tempo
       terminationGracePeriodSeconds: 30
       topologySpreadConstraints:
-      - maxSkew: 1
+      - labelSelector:
+          matchLabels:
+            app.kubernetes.io/component: querier
+            app.kubernetes.io/instance: my-lgtm-distributed
+            app.kubernetes.io/name: tempo
+        maxSkew: 1
         topologyKey: topology.kubernetes.io/zone
         whenUnsatisfiable: ScheduleAnyway
-        labelSelector:
-          matchLabels:
-            app.kubernetes.io/name: tempo
-            app.kubernetes.io/instance: my-lgtm-distributed
-            app.kubernetes.io/component: querier
-      affinity:
-        podAntiAffinity:
-          requiredDuringSchedulingIgnoredDuringExecution:
-          - labelSelector:
-              matchLabels:
-                app.kubernetes.io/name: tempo
-                app.kubernetes.io/instance: my-lgtm-distributed
-                app.kubernetes.io/component: querier
-            topologyKey: kubernetes.io/hostname
-          preferredDuringSchedulingIgnoredDuringExecution:
-          - weight: 100
-            podAffinityTerm:
-              labelSelector:
-                matchLabels:
-                  app.kubernetes.io/name: tempo
-                  app.kubernetes.io/instance: my-lgtm-distributed
-                  app.kubernetes.io/component: querier
-              topologyKey: topology.kubernetes.io/zone
       volumes:
-      - name: config
-        configMap:
-          name: my-lgtm-distributed-tempo-config
+      - configMap:
           items:
           - key: tempo.yaml
             path: tempo.yaml
-      - name: runtime-config
-        configMap:
-          name: my-lgtm-distributed-tempo-runtime
+          name: my-lgtm-distributed-tempo-config
+        name: config
+      - configMap:
           items:
           - key: overrides.yaml
             path: overrides.yaml
-      - name: tempo-querier-store
-        emptyDir: {}
+          name: my-lgtm-distributed-tempo-runtime
+        name: runtime-config
+      - emptyDir: {}
+        name: tempo-querier-store
+      automountServiceAccountToken: false
```

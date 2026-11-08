# case_075 · StatefulSet `my-grafana-loki-memcachedfrontend`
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
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.fsGroup` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,6 +2,4 @@
 kind: StatefulSet
 metadata:
-  name: my-grafana-loki-memcachedfrontend
-  namespace: default
   labels:
     app.kubernetes.io/instance: my-grafana-loki
@@ -10,17 +8,17 @@
     app.kubernetes.io/version: 1.6.29
     helm.sh/chart: memcachedfrontend-7.4.13
+  name: my-grafana-loki-memcachedfrontend
+  namespace: custom-namespace
 spec:
+  podManagementPolicy: Parallel
+  replicas: 1
   selector:
     matchLabels:
       app.kubernetes.io/instance: my-grafana-loki
       app.kubernetes.io/name: memcachedfrontend
-  replicas: 1
-  podManagementPolicy: Parallel
   serviceName: my-grafana-loki-memcachedfrontend
-  updateStrategy:
-    rollingUpdate: {}
-    type: RollingUpdate
   template:
     metadata:
+      annotations: null
       labels:
         app.kubernetes.io/instance: my-grafana-loki
@@ -29,8 +27,7 @@
         app.kubernetes.io/version: 1.6.29
         helm.sh/chart: memcachedfrontend-7.4.13
-      annotations: null
     spec:
-      automountServiceAccountToken: false
       affinity:
+        nodeAffinity: null
         podAffinity: null
         podAntiAffinity:
@@ -43,38 +40,18 @@
               topologyKey: kubernetes.io/hostname
             weight: 1
-        nodeAffinity: null
-      securityContext:
-        fsGroup: 1001
-        fsGroupChangePolicy: Always
-        supplementalGroups: []
-        sysctls: []
-      serviceAccountName: my-grafana-loki-memcachedfrontend
-      enableServiceLinks: true
+      automountServiceAccountToken: false
       containers:
-      - name: memcached
-        image: docker.io/bitnami/memcached:1.6.29-debian-12-r6
-        imagePullPolicy: IfNotPresent
-        securityContext:
-          allowPrivilegeEscalation: false
-          capabilities:
-            drop:
-            - ALL
-          privileged: false
-          readOnlyRootFilesystem: true
-          runAsGroup: 1001
-          runAsNonRoot: true
-          runAsUser: 1001
-          seLinuxOptions: {}
-          seccompProfile:
-            type: RuntimeDefault
-        env:
+      - env:
         - name: BITNAMI_DEBUG
           value: 'false'
         - name: MEMCACHED_PORT_NUMBER
           value: '11211'
-        ports:
-        - name: memcache
-          containerPort: 11211
+        image: docker.io/bitnami/memcached@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+        imagePullPolicy: Always
         livenessProbe:
+          exec:
+            command:
+            - pgrep
+            - memcached
           failureThreshold: 6
           initialDelaySeconds: 30
@@ -82,8 +59,8 @@
           successThreshold: 1
           timeoutSeconds: 5
-          exec:
-            command:
-            - pgrep
-            - memcached
+        name: memcached
+        ports:
+        - containerPort: 11211
+          name: memcache
         readinessProbe:
           failureThreshold: 6
@@ -91,7 +68,7 @@
           periodSeconds: 5
           successThreshold: 1
-          timeoutSeconds: 3
           tcpSocket:
             port: memcache
+          timeoutSeconds: 3
         resources:
           limits:
@@ -103,12 +80,35 @@
             ephemeral-storage: 50Mi
             memory: 128Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          privileged: false
+          readOnlyRootFilesystem: true
+          runAsGroup: 10000
+          runAsNonRoot: true
+          runAsUser: 10000
+          seLinuxOptions: {}
+          seccompProfile:
+            type: RuntimeDefault
         volumeMounts:
-        - name: empty-dir
-          mountPath: /opt/bitnami/memcached/conf
+        - mountPath: /opt/bitnami/memcached/conf
+          name: empty-dir
           subPath: app-conf-dir
-        - name: empty-dir
-          mountPath: /tmp
+        - mountPath: /tmp
+          name: empty-dir
           subPath: tmp-dir
+      enableServiceLinks: true
+      securityContext:
+        fsGroup: 10000
+        fsGroupChangePolicy: Always
+        supplementalGroups: []
+        sysctls: []
+      serviceAccountName: my-grafana-loki-memcachedfrontend
       volumes:
-      - name: empty-dir
-        emptyDir: {}
+      - emptyDir: {}
+        name: empty-dir
+  updateStrategy:
+    rollingUpdate: {}
+    type: RollingUpdate
```

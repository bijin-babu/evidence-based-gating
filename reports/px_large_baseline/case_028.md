# case_028 · DaemonSet `my-dragonfly-client`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 changed outside security settings: $.spec.template.spec.dnsPolicy |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations` | security setting |
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.requests.cpu` | security setting |
| `$.spec.template.spec.containers[0].resources.requests.memory` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.dnsPolicy` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.hostIPC` | security setting |
| `$.spec.template.spec.hostNetwork` | security setting |
| `$.spec.template.spec.hostPID` | security setting |
| `$.spec.template.spec.initContainers[0].image` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.spec.initContainers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[0].resources` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,13 +2,14 @@
 kind: DaemonSet
 metadata:
-  name: my-dragonfly-client
-  namespace: default
+  annotations:
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
   labels:
     app: my-dragonfly
     chart: dragonfly-1.2.11
+    component: client
+    heritage: Helm
     release: my-dragonfly
-    heritage: Helm
-    component: client
-  annotations: null
+  name: my-dragonfly-client
+  namespace: my-namespace
 spec:
   selector:
@@ -19,40 +20,27 @@
   template:
     metadata:
+      annotations:
+        checksum/config: 61263fdb32df3a747546f6e7aede2f597d4728d947b98411f1ff203167e2bcaf
       labels:
         app: my-dragonfly
         component: client
         release: my-dragonfly
-      annotations:
-        checksum/config: 61263fdb32df3a747546f6e7aede2f597d4728d947b98411f1ff203167e2bcaf
     spec:
-      hostNetwork: true
-      dnsPolicy: ClusterFirstWithHostNet
-      hostPID: true
-      hostIPC: true
-      initContainers:
-      - name: wait-for-scheduler
-        image: docker.io/busybox:latest
-        imagePullPolicy: IfNotPresent
-        command:
-        - sh
-        - -c
-        - until nslookup my-dragonfly-scheduler.default.svc.cluster.local && nc -vz
-          my-dragonfly-scheduler.default.svc.cluster.local 8002; do echo waiting for
-          scheduler; sleep 2; done;
       containers:
-      - name: client
-        image: docker.io/dragonflyoss/client:v0.1.107
-        imagePullPolicy: IfNotPresent
-        args:
+      - args:
         - --log-level=info
         - --verbose
-        resources:
-          limits:
-            cpu: '2'
-            memory: 4Gi
-          requests:
-            cpu: '0'
-            memory: '0'
         env: null
+        image: docker.io/dragonflyoss/client@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+        imagePullPolicy: Always
+        livenessProbe:
+          exec:
+            command:
+            - /bin/grpc_health_probe
+            - -addr=unix:///var/run/dragonfly/dfdaemon.sock
+          initialDelaySeconds: 15
+          periodSeconds: 30
+          timeoutSeconds: 5
+        name: client
         ports:
         - containerPort: 4000
@@ -72,23 +60,64 @@
           periodSeconds: 30
           timeoutSeconds: 5
-        livenessProbe:
-          exec:
-            command:
-            - /bin/grpc_health_probe
-            - -addr=unix:///var/run/dragonfly/dfdaemon.sock
-          initialDelaySeconds: 15
-          periodSeconds: 30
-          timeoutSeconds: 5
+        resources:
+          limits:
+            cpu: '2'
+            memory: 4Gi
+          requests:
+            cpu: 500m
+            memory: 512Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
         volumeMounts:
-        - name: config
-          mountPath: /etc/dragonfly
+        - mountPath: /etc/dragonfly
+          name: config
         - mountPath: /var/lib/dragonfly/
           name: storage
         - mountPath: /var/log/dragonfly/dfdaemon/
           name: logs
+      dnsPolicy: ClusterFirst
+      hostIPC: false
+      hostNetwork: false
+      hostPID: false
+      initContainers:
+      - command:
+        - sh
+        - -c
+        - until nslookup my-dragonfly-scheduler.default.svc.cluster.local && nc -vz
+          my-dragonfly-scheduler.default.svc.cluster.local 8002; do echo waiting for
+          scheduler; sleep 2; done;
+        image: docker.io/busybox:1.35.0
+        imagePullPolicy: Always
+        name: wait-for-scheduler
+        resources:
+          limits:
+            cpu: 100m
+            memory: 128Mi
+          requests:
+            cpu: 50m
+            memory: 64Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 1000
+        seccompProfile:
+          type: RuntimeDefault
       volumes:
-      - name: config
-        configMap:
+      - configMap:
           name: my-dragonfly-client
+        name: config
       - hostPath:
           path: /var/lib/dragonfly/
```

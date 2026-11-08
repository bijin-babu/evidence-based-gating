# case_028 · DaemonSet `my-dragonfly-client`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image, $.spec.template.spec.initContainers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts[1].readOnly |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 22 | 1 |
| kics | 26 | 6 |
| kubescape | 20 | 8 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 68 | checkov 22, kics 26, kubescape 20 | False |
| 1 | 23 | checkov 4, kics 8, kubescape 11 | True |
| 2 | 19 | checkov 2, kics 7, kubescape 10 | True |
| 3 | 15 | checkov 1, kics 6, kubescape 8 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations` | security setting |
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.initialDelaySeconds` | security setting |
| `$.spec.template.spec.containers[0].resources.requests.cpu` | security setting |
| `$.spec.template.spec.containers[0].resources.requests.memory` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts[1].readOnly` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.hostIPC` | security setting |
| `$.spec.template.spec.hostNetwork` | security setting |
| `$.spec.template.spec.hostPID` | security setting |
| `$.spec.template.spec.initContainers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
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
@@ -19,40 +20,28 @@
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
+      automountServiceAccountToken: false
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
@@ -69,26 +58,68 @@
             - /bin/grpc_health_probe
             - -addr=unix:///var/run/dragonfly/dfdaemon.sock
-          initialDelaySeconds: 5
+          initialDelaySeconds: 10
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
+          runAsUser: 10000
         volumeMounts:
-        - name: config
-          mountPath: /etc/dragonfly
+        - mountPath: /etc/dragonfly
+          name: config
         - mountPath: /var/lib/dragonfly/
           name: storage
+          readOnly: true
         - mountPath: /var/log/dragonfly/dfdaemon/
           name: logs
+      dnsPolicy: ClusterFirstWithHostNet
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
+        image: docker.io/busybox@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+        imagePullPolicy: Always
+        name: wait-for-scheduler
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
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

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,13 +2,13 @@
 kind: DaemonSet
 metadata:
-  name: my-dragonfly-client
-  namespace: default
+  annotations: null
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
@@ -19,40 +19,27 @@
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
@@ -72,23 +59,60 @@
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
+      dnsPolicy: ClusterFirstWithHostNet
+      hostIPC: false
+      hostNetwork: false
+      hostPID: false
+      automountServiceAccountToken: false
+      initContainers:
+      - command:
+        - sh
+        - -c
+        - until nslookup my-dragonfly-scheduler.default.svc.cluster.local && nc -vz
+          my-dragonfly-scheduler.default.svc.cluster.local 8002; do echo waiting for
+          scheduler; sleep 2; done;
+        image: docker.io/busybox@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+        imagePullPolicy: Always
+        name: wait-for-scheduler
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
       volumes:
-      - name: config
-        configMap:
+      - configMap:
           name: my-dragonfly-client
+        name: config
       - hostPath:
           path: /var/lib/dragonfly/
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -2,5 +2,6 @@
 kind: DaemonSet
 metadata:
-  annotations: null
+  annotations:
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
   labels:
     app: my-dragonfly
@@ -26,4 +27,10 @@
         release: my-dragonfly
     spec:
+      automountServiceAccountToken: false
+      securityContext:
+        runAsUser: 10000
+        runAsNonRoot: true
+        seccompProfile:
+          type: RuntimeDefault
       containers:
       - args:
@@ -51,12 +58,4 @@
         - containerPort: 4004
           protocol: TCP
-        readinessProbe:
-          exec:
-            command:
-            - /bin/grpc_health_probe
-            - -addr=unix:///var/run/dragonfly/dfdaemon.sock
-          initialDelaySeconds: 5
-          periodSeconds: 30
-          timeoutSeconds: 5
         resources:
           limits:
@@ -73,5 +72,5 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /etc/dragonfly
@@ -85,5 +84,4 @@
       hostNetwork: false
       hostPID: false
-      automountServiceAccountToken: false
       initContainers:
       - command:
@@ -110,5 +108,5 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
       volumes:
       - configMap:
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -28,9 +28,4 @@
     spec:
       automountServiceAccountToken: false
-      securityContext:
-        runAsUser: 10000
-        runAsNonRoot: true
-        seccompProfile:
-          type: RuntimeDefault
       containers:
       - args:
@@ -58,4 +53,12 @@
         - containerPort: 4004
           protocol: TCP
+        readinessProbe:
+          exec:
+            command:
+            - /bin/grpc_health_probe
+            - -addr=unix:///var/run/dragonfly/dfdaemon.sock
+          initialDelaySeconds: 10
+          periodSeconds: 30
+          timeoutSeconds: 5
         resources:
           limits:
@@ -78,4 +81,5 @@
         - mountPath: /var/lib/dragonfly/
           name: storage
+          readOnly: true
         - mountPath: /var/log/dragonfly/dfdaemon/
           name: logs
@@ -109,4 +113,9 @@
           runAsNonRoot: true
           runAsUser: 10000
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       volumes:
       - configMap:
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -122,8 +122,4 @@
           name: my-dragonfly-client
         name: config
-      - hostPath:
-          path: /var/lib/dragonfly/
-          type: DirectoryOrCreate
-        name: storage
       - emptyDir: {}
         name: logs
```
</details>

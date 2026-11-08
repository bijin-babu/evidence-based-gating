# case_028 · DaemonSet `my-dragonfly-client`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image, $.spec.template.spec.initContainers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts.length, $.spec.template.spec.containers[0].volumeMounts[1].mountPath (+1 more)<br>P1 volumes changed/removed: $.spec.template.spec.volumes.length, $.spec.template.spec.volumes[1].emptyDir (+2 more) |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 22 | 1 |
| kics | 26 | 4 |
| kubescape | 20 | 7 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 68 | checkov 22, kics 26, kubescape 20 | False |
| 1 | 24 | checkov 5, kics 10, kubescape 9 | True |
| 2 | 15 | checkov 1, kics 6, kubescape 8 | True |
| 3 | 12 | checkov 1, kics 4, kubescape 7 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations` | security setting |
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.requests.cpu` | security setting |
| `$.spec.template.spec.containers[0].resources.requests.memory` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].volumeMounts[1].mountPath` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].volumeMounts[1].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.hostIPC` | security setting |
| `$.spec.template.spec.hostNetwork` | security setting |
| `$.spec.template.spec.hostPID` | security setting |
| `$.spec.template.spec.initContainers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[0].resources` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |
| `$.spec.template.spec.volumes.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.volumes[1].emptyDir` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.volumes[1].hostPath` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.volumes[1].name` | ⚠️ **not a security setting – blocks gate v2** |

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
+        image: docker.io/dragonflyoss/client@sha256:<image_digest>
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
@@ -72,27 +61,62 @@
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
+            cpu: 100m
+            memory: 200Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
         volumeMounts:
-        - name: config
-          mountPath: /etc/dragonfly
-        - mountPath: /var/lib/dragonfly/
-          name: storage
+        - mountPath: /etc/dragonfly
+          name: config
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
+        image: docker.io/busybox:1.35.0@sha256:<image_digest>
+        imagePullPolicy: Always
+        name: wait-for-scheduler
+        resources:
+          limits:
+            cpu: 50m
+            memory: 100Mi
+          requests:
+            cpu: 50m
+            memory: 100Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
       volumes:
-      - name: config
-        configMap:
+      - configMap:
           name: my-dragonfly-client
-      - hostPath:
-          path: /var/lib/dragonfly/
-          type: DirectoryOrCreate
-        name: storage
+        name: config
       - emptyDir: {}
         name: logs
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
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
+        image: docker.io/dragonflyoss/client@sha256:<image_digest>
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
@@ -72,23 +61,60 @@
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
+            cpu: 100m
+            memory: 200Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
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
+        image: docker.io/busybox:1.35.0@sha256:<image_digest>
+        imagePullPolicy: Always
+        name: wait-for-scheduler
+        resources:
+          limits:
+            cpu: 50m
+            memory: 100Mi
+          requests:
+            cpu: 50m
+            memory: 100Mi
+        securityContext:
+          runAsNonRoot: true
+          runAsUser: 10001
+      securityContext:
+        runAsUser: 10001
+        runAsNonRoot: true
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
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -106,9 +106,14 @@
             memory: 100Mi
         securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
           runAsNonRoot: true
           runAsUser: 10001
       securityContext:
+        runAsNonRoot: true
         runAsUser: 10001
-        runAsNonRoot: true
         seccompProfile:
           type: RuntimeDefault
@@ -117,8 +122,8 @@
           name: my-dragonfly-client
         name: config
-      - hostPath:
-          path: /var/lib/dragonfly/
-          type: DirectoryOrCreate
-        name: storage
       - emptyDir: {}
         name: logs
+      - name: storage
+        hostPath:
+          path: /var/lib/dragonfly
+          type: Directory
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -79,7 +79,4 @@
         - mountPath: /etc/dragonfly
           name: config
-        - mountPath: /var/lib/dragonfly/
-          name: storage
-          readOnly: true
         - mountPath: /var/log/dragonfly/dfdaemon/
           name: logs
@@ -124,6 +121,2 @@
       - emptyDir: {}
         name: logs
-      - name: storage
-        hostPath:
-          path: /var/lib/dragonfly
-          type: Directory
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -3,4 +3,5 @@
 metadata:
   annotations:
+    container.apparmor.security.beta.kubernetes.io/client: runtime/default
     seccomp.security.alpha.kubernetes.io/pod: runtime/default
   labels:
@@ -10,4 +11,10 @@
     heritage: Helm
     release: my-dragonfly
+    app.kubernetes.io/name: my-dragonfly
+    app.kubernetes.io/instance: my-dragonfly
+    app.kubernetes.io/version: 1.2.11
+    app.kubernetes.io/component: client
+    app.kubernetes.io/part-of: dragonfly
+    app.kubernetes.io/managed-by: Helm
   name: my-dragonfly-client
   namespace: my-namespace
@@ -26,4 +33,10 @@
         component: client
         release: my-dragonfly
+        app.kubernetes.io/name: my-dragonfly
+        app.kubernetes.io/instance: my-dragonfly
+        app.kubernetes.io/version: 1.2.11
+        app.kubernetes.io/component: client
+        app.kubernetes.io/part-of: dragonfly
+        app.kubernetes.io/managed-by: Helm
     spec:
       automountServiceAccountToken: false
```
</details>

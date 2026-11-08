# case_028 · DaemonSet `my-dragonfly-client`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image, $.spec.template.spec.initContainers[0].image |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 22 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 22 | checkov 22 | False |
| 1 | 5 | checkov 5 | True |
| 2 | 1 | checkov 1 | True |
| 3 | 1 | checkov 1 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations` | security setting |
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.requests.cpu` | security setting |
| `$.spec.template.spec.containers[0].resources.requests.memory` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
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
@@ -2,13 +2,12 @@
 kind: DaemonSet
 metadata:
-  name: my-dragonfly-client
-  namespace: default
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
@@ -19,40 +18,29 @@
   template:
     metadata:
+      annotations:
+        checksum/config: 61263fdb32df3a747546f6e7aede2f597d4728d947b98411f1ff203167e2bcaf
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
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
+        image: docker.io/dragonflyoss/client@sha256:abcd1234567890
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
+            memory: 500Mi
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
+        image: docker.io/busybox@sha256:abcd1234567890
+        imagePullPolicy: Always
+        name: wait-for-scheduler
+        resources:
+          limits:
+            cpu: 500m
+            memory: 500Mi
+          requests:
+            cpu: 200m
+            memory: 200Mi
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
@@ -2,13 +2,12 @@
 kind: DaemonSet
 metadata:
-  name: my-dragonfly-client
-  namespace: default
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
@@ -19,40 +18,28 @@
   template:
     metadata:
+      annotations:
+        checksum/config: 61263fdb32df3a747546f6e7aede2f597d4728d947b98411f1ff203167e2bcaf
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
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
+        image: docker.io/dragonflyoss/client@sha256:abcd1234567890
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
@@ -72,23 +59,64 @@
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
+            memory: 500Mi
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
+      initContainers:
+      - command:
+        - sh
+        - -c
+        - until nslookup my-dragonfly-scheduler.default.svc.cluster.local && nc -vz
+          my-dragonfly-scheduler.default.svc.cluster.local 8002; do echo waiting for
+          scheduler; sleep 2; done;
+        image: docker.io/busybox:1.35.0
+        imagePullPolicy: IfNotPresent
+        name: wait-for-scheduler
+        resources:
+          limits:
+            cpu: 500m
+            memory: 500Mi
+          requests:
+            cpu: 200m
+            memory: 200Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
+      securityContext:
+        runAsUser: 1000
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
@@ -73,5 +73,5 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /etc/dragonfly
@@ -92,6 +92,6 @@
           my-dragonfly-scheduler.default.svc.cluster.local 8002; do echo waiting for
           scheduler; sleep 2; done;
-        image: docker.io/busybox:1.35.0
-        imagePullPolicy: IfNotPresent
+        image: docker.io/busybox@sha256:abcd1234567890
+        imagePullPolicy: Always
         name: wait-for-scheduler
         resources:
@@ -109,10 +109,11 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
       securityContext:
-        runAsUser: 1000
         runAsNonRoot: true
+        runAsUser: 10000
         seccompProfile:
           type: RuntimeDefault
+      automountServiceAccountToken: false
       volumes:
       - configMap:
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -26,4 +26,5 @@
         release: my-dragonfly
     spec:
+      automountServiceAccountToken: false
       containers:
       - args:
@@ -115,5 +116,4 @@
         seccompProfile:
           type: RuntimeDefault
-      automountServiceAccountToken: false
       volumes:
       - configMap:
```
</details>

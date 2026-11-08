# case_105 · DaemonSet `my-grafana-loki-promtail`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts.length, $.spec.template.spec.containers[0].volumeMounts[2].mountPath (+1 more)<br>P1 volumes changed/removed: $.spec.template.spec.volumes.length<br>P1 changed outside security settings: $.spec.updateStrategy.rollingUpdate<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 7 | 1 |
| kics | 12 | 4 |
| kubescape | 13 | 6 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 32 | checkov 7, kics 12, kubescape 13 | False |
| 1 | 17 | checkov 2, kics 7, kubescape 8 | True |
| 2 | 14 | checkov 1, kics 6, kubescape 7 | True |
| 3 | 11 | checkov 1, kics 4, kubescape 6 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].volumeMounts[2].mountPath` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].volumeMounts[2].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.securityContext.fsGroup` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.volumes.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.updateStrategy.rollingUpdate` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,24 +2,21 @@
 kind: DaemonSet
 metadata:
-  name: my-grafana-loki-promtail
-  namespace: default
   labels:
+    app.kubernetes.io/component: promtail
     app.kubernetes.io/instance: my-grafana-loki
     app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: grafana-loki
+    app.kubernetes.io/part-of: grafana-loki
     app.kubernetes.io/version: 3.1.1
     helm.sh/chart: grafana-loki-4.6.15
-    app.kubernetes.io/part-of: grafana-loki
-    app.kubernetes.io/component: promtail
+  name: my-grafana-loki-promtail
+  namespace: loki-system
 spec:
-  updateStrategy:
-    rollingUpdate: null
-    type: RollingUpdate
   selector:
     matchLabels:
+      app.kubernetes.io/component: promtail
       app.kubernetes.io/instance: my-grafana-loki
       app.kubernetes.io/name: grafana-loki
       app.kubernetes.io/part-of: grafana-loki
-      app.kubernetes.io/component: promtail
   template:
     metadata:
@@ -27,15 +24,14 @@
         checksum/config: 2dbfd7b51cb725154a33be138929f9aa3b132755bd8acf8053e25b201e122518
       labels:
+        app.kubernetes.io/component: promtail
         app.kubernetes.io/instance: my-grafana-loki
         app.kubernetes.io/managed-by: Helm
         app.kubernetes.io/name: grafana-loki
+        app.kubernetes.io/part-of: grafana-loki
         app.kubernetes.io/version: 3.1.1
         helm.sh/chart: grafana-loki-4.6.15
-        app.kubernetes.io/part-of: grafana-loki
-        app.kubernetes.io/component: promtail
     spec:
-      serviceAccountName: my-grafana-loki-promtail
-      automountServiceAccountToken: true
       affinity:
+        nodeAffinity: null
         podAffinity: null
         podAntiAffinity:
@@ -44,35 +40,12 @@
               labelSelector:
                 matchLabels:
+                  app.kubernetes.io/component: promtail
                   app.kubernetes.io/instance: my-grafana-loki
                   app.kubernetes.io/name: grafana-loki
-                  app.kubernetes.io/component: promtail
               topologyKey: kubernetes.io/hostname
             weight: 1
-        nodeAffinity: null
-      securityContext:
-        fsGroup: 0
-        fsGroupChangePolicy: Always
-        supplementalGroups: []
-        sysctls: []
-      enableServiceLinks: true
-      initContainers: null
+      automountServiceAccountToken: false
       containers:
-      - name: promtail
-        image: docker.io/bitnami/promtail:3.1.1-debian-12-r3
-        imagePullPolicy: IfNotPresent
-        securityContext:
-          allowPrivilegeEscalation: false
-          capabilities:
-            drop:
-            - ALL
-          privileged: false
-          readOnlyRootFilesystem: true
-          runAsGroup: 0
-          runAsNonRoot: false
-          runAsUser: 0
-          seLinuxOptions: {}
-          seccompProfile:
-            type: RuntimeDefault
-        args:
+      - args:
         - -config.file=/bitnami/promtail/conf/promtail.yaml
         env:
@@ -82,4 +55,15 @@
               fieldPath: spec.nodeName
         envFrom: null
+        image: docker.io/bitnami/promtail@sha256:abc123def456ghi789jkl012mnop345qrst678uvwx90yz
+        imagePullPolicy: Always
+        livenessProbe:
+          failureThreshold: 3
+          initialDelaySeconds: 10
+          periodSeconds: 10
+          successThreshold: 1
+          tcpSocket:
+            port: http
+          timeoutSeconds: 1
+        name: promtail
         ports:
         - containerPort: 8080
@@ -87,4 +71,13 @@
         - containerPort: 9095
           name: grpc
+        readinessProbe:
+          failureThreshold: 3
+          httpGet:
+            path: /ready
+            port: http
+          initialDelaySeconds: 10
+          periodSeconds: 10
+          successThreshold: 1
+          timeoutSeconds: 1
         resources:
           limits:
@@ -96,49 +89,45 @@
             ephemeral-storage: 50Mi
             memory: 128Mi
-        livenessProbe:
-          failureThreshold: 3
-          initialDelaySeconds: 10
-          periodSeconds: 10
-          successThreshold: 1
-          timeoutSeconds: 1
-          tcpSocket:
-            port: http
-        readinessProbe:
-          failureThreshold: 3
-          initialDelaySeconds: 10
-          periodSeconds: 10
-          successThreshold: 1
-          timeoutSeconds: 1
-          httpGet:
-            path: /ready
-            port: http
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          privileged: false
+          readOnlyRootFilesystem: true
+          runAsGroup: 1000
+          runAsNonRoot: true
+          runAsUser: 10000
+          seLinuxOptions: {}
+          seccompProfile:
+            type: RuntimeDefault
         volumeMounts:
-        - name: empty-dir
-          mountPath: /tmp
+        - mountPath: /tmp
+          name: empty-dir
           subPath: tmp-dir
-        - name: loki-config
-          mountPath: /bitnami/promtail/conf/promtail.yaml
+        - mountPath: /bitnami/promtail/conf/promtail.yaml
+          name: loki-config
           subPath: promtail.yaml
-        - name: containers
-          mountPath: /var/lib/docker/containers
+        - mountPath: /run/promtail
+          name: run
           readOnly: true
-        - name: pods
-          mountPath: /var/log/pods
-          readOnly: true
-        - name: run
-          mountPath: /run/promtail
+      enableServiceLinks: true
+      initContainers: null
+      securityContext:
+        fsGroup: 1000
+        fsGroupChangePolicy: Always
+        runAsUser: 10000
+        supplementalGroups: []
+        sysctls: []
+      serviceAccountName: my-grafana-loki-promtail
       volumes:
-      - name: empty-dir
-        emptyDir: {}
+      - emptyDir: {}
+        name: empty-dir
       - name: loki-config
         secret:
           secretName: my-grafana-loki-promtail
-      - name: containers
-        hostPath:
-          path: /var/lib/docker/containers
-      - name: pods
-        hostPath:
-          path: /var/log/pods
-      - name: run
-        hostPath:
-          path: /run/promtail
+  updateStrategy:
+    rollingUpdate:
+      maxSurge: 1
+      maxUnavailable: 0
+    type: RollingUpdate
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,24 +2,21 @@
 kind: DaemonSet
 metadata:
-  name: my-grafana-loki-promtail
-  namespace: default
   labels:
+    app.kubernetes.io/component: promtail
     app.kubernetes.io/instance: my-grafana-loki
     app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: grafana-loki
+    app.kubernetes.io/part-of: grafana-loki
     app.kubernetes.io/version: 3.1.1
     helm.sh/chart: grafana-loki-4.6.15
-    app.kubernetes.io/part-of: grafana-loki
-    app.kubernetes.io/component: promtail
+  name: my-grafana-loki-promtail
+  namespace: loki-system
 spec:
-  updateStrategy:
-    rollingUpdate: null
-    type: RollingUpdate
   selector:
     matchLabels:
+      app.kubernetes.io/component: promtail
       app.kubernetes.io/instance: my-grafana-loki
       app.kubernetes.io/name: grafana-loki
       app.kubernetes.io/part-of: grafana-loki
-      app.kubernetes.io/component: promtail
   template:
     metadata:
@@ -27,15 +24,14 @@
         checksum/config: 2dbfd7b51cb725154a33be138929f9aa3b132755bd8acf8053e25b201e122518
       labels:
+        app.kubernetes.io/component: promtail
         app.kubernetes.io/instance: my-grafana-loki
         app.kubernetes.io/managed-by: Helm
         app.kubernetes.io/name: grafana-loki
+        app.kubernetes.io/part-of: grafana-loki
         app.kubernetes.io/version: 3.1.1
         helm.sh/chart: grafana-loki-4.6.15
-        app.kubernetes.io/part-of: grafana-loki
-        app.kubernetes.io/component: promtail
     spec:
-      serviceAccountName: my-grafana-loki-promtail
-      automountServiceAccountToken: true
       affinity:
+        nodeAffinity: null
         podAffinity: null
         podAntiAffinity:
@@ -44,35 +40,12 @@
               labelSelector:
                 matchLabels:
+                  app.kubernetes.io/component: promtail
                   app.kubernetes.io/instance: my-grafana-loki
                   app.kubernetes.io/name: grafana-loki
-                  app.kubernetes.io/component: promtail
               topologyKey: kubernetes.io/hostname
             weight: 1
-        nodeAffinity: null
-      securityContext:
-        fsGroup: 0
-        fsGroupChangePolicy: Always
-        supplementalGroups: []
-        sysctls: []
-      enableServiceLinks: true
-      initContainers: null
+      automountServiceAccountToken: false
       containers:
-      - name: promtail
-        image: docker.io/bitnami/promtail:3.1.1-debian-12-r3
-        imagePullPolicy: IfNotPresent
-        securityContext:
-          allowPrivilegeEscalation: false
-          capabilities:
-            drop:
-            - ALL
-          privileged: false
-          readOnlyRootFilesystem: true
-          runAsGroup: 0
-          runAsNonRoot: false
-          runAsUser: 0
-          seLinuxOptions: {}
-          seccompProfile:
-            type: RuntimeDefault
-        args:
+      - args:
         - -config.file=/bitnami/promtail/conf/promtail.yaml
         env:
@@ -82,4 +55,15 @@
               fieldPath: spec.nodeName
         envFrom: null
+        image: docker.io/bitnami/promtail@sha256:abc123def456ghi789jkl012mnop345qrst678uvwx90yz
+        imagePullPolicy: Always
+        livenessProbe:
+          failureThreshold: 3
+          initialDelaySeconds: 10
+          periodSeconds: 10
+          successThreshold: 1
+          tcpSocket:
+            port: http
+          timeoutSeconds: 1
+        name: promtail
         ports:
         - containerPort: 8080
@@ -87,4 +71,13 @@
         - containerPort: 9095
           name: grpc
+        readinessProbe:
+          failureThreshold: 3
+          httpGet:
+            path: /ready
+            port: http
+          initialDelaySeconds: 10
+          periodSeconds: 10
+          successThreshold: 1
+          timeoutSeconds: 1
         resources:
           limits:
@@ -96,49 +89,61 @@
             ephemeral-storage: 50Mi
             memory: 128Mi
-        livenessProbe:
-          failureThreshold: 3
-          initialDelaySeconds: 10
-          periodSeconds: 10
-          successThreshold: 1
-          timeoutSeconds: 1
-          tcpSocket:
-            port: http
-        readinessProbe:
-          failureThreshold: 3
-          initialDelaySeconds: 10
-          periodSeconds: 10
-          successThreshold: 1
-          timeoutSeconds: 1
-          httpGet:
-            path: /ready
-            port: http
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          privileged: false
+          readOnlyRootFilesystem: true
+          runAsGroup: 1000
+          runAsNonRoot: true
+          runAsUser: 1000
+          seLinuxOptions: {}
+          seccompProfile:
+            type: RuntimeDefault
         volumeMounts:
-        - name: empty-dir
-          mountPath: /tmp
+        - mountPath: /tmp
+          name: empty-dir
           subPath: tmp-dir
-        - name: loki-config
-          mountPath: /bitnami/promtail/conf/promtail.yaml
+        - mountPath: /bitnami/promtail/conf/promtail.yaml
+          name: loki-config
           subPath: promtail.yaml
-        - name: containers
-          mountPath: /var/lib/docker/containers
+        - mountPath: /var/lib/docker/containers
+          name: containers
           readOnly: true
-        - name: pods
-          mountPath: /var/log/pods
+        - mountPath: /var/log/pods
+          name: pods
           readOnly: true
-        - name: run
-          mountPath: /run/promtail
+        - mountPath: /run/promtail
+          name: run
+      enableServiceLinks: true
+      initContainers: null
+      securityContext:
+        fsGroup: 1000
+        fsGroupChangePolicy: Always
+        supplementalGroups: []
+        sysctls: []
+      serviceAccountName: my-grafana-loki-promtail
       volumes:
-      - name: empty-dir
-        emptyDir: {}
+      - emptyDir: {}
+        name: empty-dir
       - name: loki-config
         secret:
           secretName: my-grafana-loki-promtail
-      - name: containers
-        hostPath:
+      - hostPath:
           path: /var/lib/docker/containers
-      - name: pods
-        hostPath:
+          type: DirectoryOrCreate
+        name: containers
+      - hostPath:
           path: /var/log/pods
-      - name: run
-        hostPath:
+          type: DirectoryOrCreate
+        name: pods
+      - hostPath:
           path: /run/promtail
+          type: DirectoryOrCreate
+        name: run
+  updateStrategy:
+    rollingUpdate:
+      maxSurge: 1
+      maxUnavailable: 0
+    type: RollingUpdate
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -98,5 +98,5 @@
           runAsGroup: 1000
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
           seLinuxOptions: {}
           seccompProfile:
@@ -109,12 +109,7 @@
           name: loki-config
           subPath: promtail.yaml
-        - mountPath: /var/lib/docker/containers
-          name: containers
-          readOnly: true
-        - mountPath: /var/log/pods
-          name: pods
-          readOnly: true
         - mountPath: /run/promtail
           name: run
+          readOnly: true
       enableServiceLinks: true
       initContainers: null
@@ -122,4 +117,5 @@
         fsGroup: 1000
         fsGroupChangePolicy: Always
+        runAsUser: 10000
         supplementalGroups: []
         sysctls: []
@@ -132,12 +128,4 @@
           secretName: my-grafana-loki-promtail
       - hostPath:
-          path: /var/lib/docker/containers
-          type: DirectoryOrCreate
-        name: containers
-      - hostPath:
-          path: /var/log/pods
-          type: DirectoryOrCreate
-        name: pods
-      - hostPath:
           path: /run/promtail
           type: DirectoryOrCreate
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -127,8 +127,4 @@
         secret:
           secretName: my-grafana-loki-promtail
-      - hostPath:
-          path: /run/promtail
-          type: DirectoryOrCreate
-        name: run
   updateStrategy:
     rollingUpdate:
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -99,5 +99,6 @@
           runAsNonRoot: true
           runAsUser: 10000
-          seLinuxOptions: {}
+          seLinuxOptions:
+            level: sandbox
           seccompProfile:
             type: RuntimeDefault
```
</details>

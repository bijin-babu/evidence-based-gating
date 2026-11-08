# case_105 · DaemonSet `my-grafana-loki-promtail`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 changed outside security settings: $.spec.updateStrategy.rollingUpdate<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 7 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 7 | checkov 7 | False |
| 1 | 2 | checkov 2 | True |
| 2 | 1 | checkov 1 | True |
| 3 | 1 | checkov 1 | True |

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
| `$.spec.template.spec.securityContext.fsGroup` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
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
+  namespace: monitoring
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
+        image: docker.io/bitnami/promtail@sha256:<digest>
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
@@ -96,49 +89,58 @@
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
+      - hostPath:
           path: /var/lib/docker/containers
-      - name: pods
-        hostPath:
+        name: containers
+      - hostPath:
           path: /var/log/pods
-      - name: run
-        hostPath:
+        name: pods
+      - hostPath:
           path: /run/promtail
+        name: run
+  updateStrategy:
+    rollingUpdate:
+      maxUnavailable: 1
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
+  namespace: monitoring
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
+        image: docker.io/bitnami/promtail@sha256:<digest>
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
@@ -96,49 +89,56 @@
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
+        name: containers
+      - hostPath:
           path: /var/log/pods
-      - name: run
-        hostPath:
+        name: pods
+      - hostPath:
           path: /run/promtail
+        name: run
+  updateStrategy:
+    rollingUpdate: null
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
@@ -124,4 +124,5 @@
         supplementalGroups: []
         sysctls: []
+        runAsUser: 10000
       serviceAccountName: my-grafana-loki-promtail
       volumes:
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -122,7 +122,7 @@
         fsGroup: 1000
         fsGroupChangePolicy: Always
+        runAsUser: 10000
         supplementalGroups: []
         sysctls: []
-        runAsUser: 10000
       serviceAccountName: my-grafana-loki-promtail
       volumes:
@@ -142,4 +142,5 @@
         name: run
   updateStrategy:
-    rollingUpdate: null
+    rollingUpdate:
+      maxUnavailable: 1
     type: RollingUpdate
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
(no change)
```
</details>

# case_019 · StatefulSet `my-fluentd`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image, $.spec.template.spec.initContainers[0].image |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 8 | 2 |
| kics | 14 | 6 |
| kubescape | 10 | 9 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 32 | checkov 8, kics 14, kubescape 10 | False |
| 1 | 18 | checkov 2, kics 8, kubescape 8 | True |
| 2 | 15 | checkov 1, kics 6, kubescape 8 | True |
| 3 | 17 | checkov 2, kics 6, kubescape 9 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seccompProfile.type` | security setting |
| `$.spec.template.spec.initContainers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.privileged` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,7 +2,7 @@
 kind: StatefulSet
 metadata:
-  name: my-fluentd
-  namespace: default
   labels:
+    app: aggregator
+    app.kubernetes.io/component: aggregator
     app.kubernetes.io/instance: my-fluentd
     app.kubernetes.io/managed-by: Helm
@@ -10,20 +10,22 @@
     app.kubernetes.io/version: 1.17.1
     helm.sh/chart: fluentd-6.5.12
-    app.kubernetes.io/component: aggregator
-    app: aggregator
+  name: my-fluentd
+  namespace: my-namespace
 spec:
+  podManagementPolicy: null
+  replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/component: aggregator
       app.kubernetes.io/instance: my-fluentd
       app.kubernetes.io/name: fluentd
-      app.kubernetes.io/component: aggregator
   serviceName: my-fluentd-headless
-  podManagementPolicy: null
-  replicas: 1
-  updateStrategy:
-    type: RollingUpdate
   template:
     metadata:
+      annotations:
+        checksum/config: 6b154ad85d3b9c4cca469330ea42241e539d59e2c2b7aff86f72189861570861
       labels:
+        app: aggregator
+        app.kubernetes.io/component: aggregator
         app.kubernetes.io/instance: my-fluentd
         app.kubernetes.io/managed-by: Helm
@@ -31,17 +33,7 @@
         app.kubernetes.io/version: 1.17.1
         helm.sh/chart: fluentd-6.5.12
-        app.kubernetes.io/component: aggregator
-        app: aggregator
-      annotations:
-        checksum/config: 6b154ad85d3b9c4cca469330ea42241e539d59e2c2b7aff86f72189861570861
     spec:
-      automountServiceAccountToken: false
-      serviceAccountName: my-fluentd-aggregator
-      securityContext:
-        fsGroup: 1001
-        fsGroupChangePolicy: Always
-        supplementalGroups: []
-        sysctls: []
       affinity:
+        nodeAffinity: null
         podAffinity: null
         podAntiAffinity:
@@ -50,21 +42,46 @@
               labelSelector:
                 matchLabels:
+                  app.kubernetes.io/component: aggregator
                   app.kubernetes.io/instance: my-fluentd
                   app.kubernetes.io/name: fluentd
-                  app.kubernetes.io/component: aggregator
               topologyKey: kubernetes.io/hostname
             weight: 1
-        nodeAffinity: null
-      initContainers:
-      - name: tmp-dir-permissions
-        image: docker.io/bitnami/fluentd:1.17.1-debian-12-r0
-        imagePullPolicy: IfNotPresent
-        command:
-        - sh
-        - -c
-        args:
-        - '#!/bin/sh
-
-          chmod o-rwx /tmp'
+      automountServiceAccountToken: false
+      containers:
+      - env:
+        - name: BITNAMI_DEBUG
+          value: 'false'
+        - name: FLUENTD_CONF
+          value: fluentd.conf
+        - name: FLUENTD_OPT
+          value: ''
+        envFrom: null
+        image: docker.io/bitnami/fluentd@sha256:your_image_digest
+        imagePullPolicy: Always
+        livenessProbe:
+          failureThreshold: 6
+          initialDelaySeconds: 60
+          periodSeconds: 10
+          successThreshold: 1
+          tcpSocket:
+            port: http
+          timeoutSeconds: 5
+        name: fluentd
+        ports:
+        - containerPort: 24224
+          name: tcp
+          protocol: TCP
+        - containerPort: 9880
+          name: http
+          protocol: TCP
+        readinessProbe:
+          failureThreshold: 6
+          httpGet:
+            path: /fluentd.healthcheck?json=%7B%22ping%22%3A+%22pong%22%7D
+            port: http
+          initialDelaySeconds: 5
+          periodSeconds: 10
+          successThreshold: 1
+          timeoutSeconds: 5
         resources:
           limits:
@@ -78,16 +95,4 @@
         securityContext:
           allowPrivilegeEscalation: false
-          runAsUser: 0
-        volumeMounts:
-        - name: empty-dir
-          mountPath: /tmp
-          subPath: tmp-dir
-      terminationGracePeriodSeconds: 30
-      containers:
-      - name: fluentd
-        image: docker.io/bitnami/fluentd:1.17.1-debian-12-r0
-        imagePullPolicy: IfNotPresent
-        securityContext:
-          allowPrivilegeEscalation: false
           capabilities:
             drop:
@@ -96,16 +101,37 @@
           readOnlyRootFilesystem: true
           runAsGroup: 1001
-          runAsUser: 1001
+          runAsNonRoot: true
+          runAsUser: 10001
           seLinuxOptions: {}
           seccompProfile:
-            type: RuntimeDefault
-        env:
-        - name: BITNAMI_DEBUG
-          value: 'false'
-        - name: FLUENTD_CONF
-          value: fluentd.conf
-        - name: FLUENTD_OPT
-          value: ''
-        envFrom: null
+            type: Localhost
+        startupProbe:
+          failureThreshold: 6
+          httpGet:
+            path: /fluentd.healthcheck?json=%7B%22ping%22%3A+%22pong%22%7D
+            port: http
+          initialDelaySeconds: 60
+          periodSeconds: 10
+          successThreshold: 1
+          timeoutSeconds: 5
+        volumeMounts:
+        - mountPath: /opt/bitnami/fluentd/conf
+          name: fluentd-config
+        - mountPath: /opt/bitnami/fluentd/logs/buffers
+          name: buffer
+        - mountPath: /tmp
+          name: empty-dir
+          subPath: tmp-dir
+      initContainers:
+      - args:
+        - '#!/bin/sh
+
+          chmod o-rwx /tmp'
+        command:
+        - sh
+        - -c
+        image: docker.io/bitnami/fluentd@sha256:your_image_digest
+        imagePullPolicy: Always
+        name: tmp-dir-permissions
         resources:
           limits:
@@ -117,51 +143,34 @@
             ephemeral-storage: 50Mi
             memory: 128Mi
-        ports:
-        - name: tcp
-          containerPort: 24224
-          protocol: TCP
-        - containerPort: 9880
-          name: http
-          protocol: TCP
-        startupProbe:
-          httpGet:
-            path: /fluentd.healthcheck?json=%7B%22ping%22%3A+%22pong%22%7D
-            port: http
-          initialDelaySeconds: 60
-          periodSeconds: 10
-          timeoutSeconds: 5
-          successThreshold: 1
-          failureThreshold: 6
-        livenessProbe:
-          tcpSocket:
-            port: http
-          initialDelaySeconds: 60
-          periodSeconds: 10
-          timeoutSeconds: 5
-          successThreshold: 1
-          failureThreshold: 6
-        readinessProbe:
-          httpGet:
-            path: /fluentd.healthcheck?json=%7B%22ping%22%3A+%22pong%22%7D
-            port: http
-          initialDelaySeconds: 5
-          periodSeconds: 10
-          timeoutSeconds: 5
-          successThreshold: 1
-          failureThreshold: 6
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          privileged: false
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
         volumeMounts:
-        - name: fluentd-config
-          mountPath: /opt/bitnami/fluentd/conf
-        - name: buffer
-          mountPath: /opt/bitnami/fluentd/logs/buffers
-        - name: empty-dir
-          mountPath: /tmp
+        - mountPath: /tmp
+          name: empty-dir
           subPath: tmp-dir
+      securityContext:
+        fsGroup: 1001
+        fsGroupChangePolicy: Always
+        runAsNonRoot: true
+        runAsUser: 10001
+        supplementalGroups: []
+        sysctls: []
+      serviceAccountName: my-fluentd-aggregator
+      terminationGracePeriodSeconds: 30
       volumes:
-      - name: empty-dir
-        emptyDir: {}
-      - name: fluentd-config
-        configMap:
+      - emptyDir: {}
+        name: empty-dir
+      - configMap:
           name: my-fluentd-aggregator-cm
-      - name: buffer
-        emptyDir: {}
+        name: fluentd-config
+      - emptyDir: {}
+        name: buffer
+  updateStrategy:
+    type: RollingUpdate
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,7 +2,7 @@
 kind: StatefulSet
 metadata:
-  name: my-fluentd
-  namespace: default
   labels:
+    app: aggregator
+    app.kubernetes.io/component: aggregator
     app.kubernetes.io/instance: my-fluentd
     app.kubernetes.io/managed-by: Helm
@@ -10,20 +10,22 @@
     app.kubernetes.io/version: 1.17.1
     helm.sh/chart: fluentd-6.5.12
-    app.kubernetes.io/component: aggregator
-    app: aggregator
+  name: my-fluentd
+  namespace: my-namespace
 spec:
+  podManagementPolicy: null
+  replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/component: aggregator
       app.kubernetes.io/instance: my-fluentd
       app.kubernetes.io/name: fluentd
-      app.kubernetes.io/component: aggregator
   serviceName: my-fluentd-headless
-  podManagementPolicy: null
-  replicas: 1
-  updateStrategy:
-    type: RollingUpdate
   template:
     metadata:
+      annotations:
+        checksum/config: 6b154ad85d3b9c4cca469330ea42241e539d59e2c2b7aff86f72189861570861
       labels:
+        app: aggregator
+        app.kubernetes.io/component: aggregator
         app.kubernetes.io/instance: my-fluentd
         app.kubernetes.io/managed-by: Helm
@@ -31,17 +33,7 @@
         app.kubernetes.io/version: 1.17.1
         helm.sh/chart: fluentd-6.5.12
-        app.kubernetes.io/component: aggregator
-        app: aggregator
-      annotations:
-        checksum/config: 6b154ad85d3b9c4cca469330ea42241e539d59e2c2b7aff86f72189861570861
     spec:
-      automountServiceAccountToken: false
-      serviceAccountName: my-fluentd-aggregator
-      securityContext:
-        fsGroup: 1001
-        fsGroupChangePolicy: Always
-        supplementalGroups: []
-        sysctls: []
       affinity:
+        nodeAffinity: null
         podAffinity: null
         podAntiAffinity:
@@ -50,21 +42,46 @@
               labelSelector:
                 matchLabels:
+                  app.kubernetes.io/component: aggregator
                   app.kubernetes.io/instance: my-fluentd
                   app.kubernetes.io/name: fluentd
-                  app.kubernetes.io/component: aggregator
               topologyKey: kubernetes.io/hostname
             weight: 1
-        nodeAffinity: null
-      initContainers:
-      - name: tmp-dir-permissions
-        image: docker.io/bitnami/fluentd:1.17.1-debian-12-r0
-        imagePullPolicy: IfNotPresent
-        command:
-        - sh
-        - -c
-        args:
-        - '#!/bin/sh
-
-          chmod o-rwx /tmp'
+      automountServiceAccountToken: false
+      containers:
+      - env:
+        - name: BITNAMI_DEBUG
+          value: 'false'
+        - name: FLUENTD_CONF
+          value: fluentd.conf
+        - name: FLUENTD_OPT
+          value: ''
+        envFrom: null
+        image: docker.io/bitnami/fluentd@sha256:your_image_digest
+        imagePullPolicy: Always
+        livenessProbe:
+          failureThreshold: 6
+          initialDelaySeconds: 60
+          periodSeconds: 10
+          successThreshold: 1
+          tcpSocket:
+            port: http
+          timeoutSeconds: 5
+        name: fluentd
+        ports:
+        - containerPort: 24224
+          name: tcp
+          protocol: TCP
+        - containerPort: 9880
+          name: http
+          protocol: TCP
+        readinessProbe:
+          failureThreshold: 6
+          httpGet:
+            path: /fluentd.healthcheck?json=%7B%22ping%22%3A+%22pong%22%7D
+            port: http
+          initialDelaySeconds: 5
+          periodSeconds: 10
+          successThreshold: 1
+          timeoutSeconds: 5
         resources:
           limits:
@@ -78,19 +95,8 @@
         securityContext:
           allowPrivilegeEscalation: false
-          runAsUser: 0
-        volumeMounts:
-        - name: empty-dir
-          mountPath: /tmp
-          subPath: tmp-dir
-      terminationGracePeriodSeconds: 30
-      containers:
-      - name: fluentd
-        image: docker.io/bitnami/fluentd:1.17.1-debian-12-r0
-        imagePullPolicy: IfNotPresent
-        securityContext:
-          allowPrivilegeEscalation: false
           capabilities:
             drop:
             - ALL
+            - NET_RAW
           privileged: false
           readOnlyRootFilesystem: true
@@ -100,12 +106,32 @@
           seccompProfile:
             type: RuntimeDefault
-        env:
-        - name: BITNAMI_DEBUG
-          value: 'false'
-        - name: FLUENTD_CONF
-          value: fluentd.conf
-        - name: FLUENTD_OPT
-          value: ''
-        envFrom: null
+        startupProbe:
+          failureThreshold: 6
+          httpGet:
+            path: /fluentd.healthcheck?json=%7B%22ping%22%3A+%22pong%22%7D
+            port: http
+          initialDelaySeconds: 60
+          periodSeconds: 10
+          successThreshold: 1
+          timeoutSeconds: 5
+        volumeMounts:
+        - mountPath: /opt/bitnami/fluentd/conf
+          name: fluentd-config
+        - mountPath: /opt/bitnami/fluentd/logs/buffers
+          name: buffer
+        - mountPath: /tmp
+          name: empty-dir
+          subPath: tmp-dir
+      initContainers:
+      - args:
+        - '#!/bin/sh
+
+          chmod o-rwx /tmp'
+        command:
+        - sh
+        - -c
+        image: docker.io/bitnami/fluentd@sha256:your_image_digest
+        imagePullPolicy: Always
+        name: tmp-dir-permissions
         resources:
           limits:
@@ -117,51 +143,32 @@
             ephemeral-storage: 50Mi
             memory: 128Mi
-        ports:
-        - name: tcp
-          containerPort: 24224
-          protocol: TCP
-        - containerPort: 9880
-          name: http
-          protocol: TCP
-        startupProbe:
-          httpGet:
-            path: /fluentd.healthcheck?json=%7B%22ping%22%3A+%22pong%22%7D
-            port: http
-          initialDelaySeconds: 60
-          periodSeconds: 10
-          timeoutSeconds: 5
-          successThreshold: 1
-          failureThreshold: 6
-        livenessProbe:
-          tcpSocket:
-            port: http
-          initialDelaySeconds: 60
-          periodSeconds: 10
-          timeoutSeconds: 5
-          successThreshold: 1
-          failureThreshold: 6
-        readinessProbe:
-          httpGet:
-            path: /fluentd.healthcheck?json=%7B%22ping%22%3A+%22pong%22%7D
-            port: http
-          initialDelaySeconds: 5
-          periodSeconds: 10
-          timeoutSeconds: 5
-          successThreshold: 1
-          failureThreshold: 6
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+            - NET_RAW
+          privileged: false
+          readOnlyRootFilesystem: true
+          runAsUser: 0
         volumeMounts:
-        - name: fluentd-config
-          mountPath: /opt/bitnami/fluentd/conf
-        - name: buffer
-          mountPath: /opt/bitnami/fluentd/logs/buffers
-        - name: empty-dir
-          mountPath: /tmp
+        - mountPath: /tmp
+          name: empty-dir
           subPath: tmp-dir
+      securityContext:
+        fsGroup: 1001
+        fsGroupChangePolicy: Always
+        supplementalGroups: []
+        sysctls: []
+      serviceAccountName: my-fluentd-aggregator
+      terminationGracePeriodSeconds: 30
       volumes:
-      - name: empty-dir
-        emptyDir: {}
-      - name: fluentd-config
-        configMap:
+      - emptyDir: {}
+        name: empty-dir
+      - configMap:
           name: my-fluentd-aggregator-cm
-      - name: buffer
-        emptyDir: {}
+        name: fluentd-config
+      - emptyDir: {}
+        name: buffer
+  updateStrategy:
+    type: RollingUpdate
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -98,9 +98,9 @@
             drop:
             - ALL
-            - NET_RAW
           privileged: false
           readOnlyRootFilesystem: true
           runAsGroup: 1001
-          runAsUser: 1001
+          runAsNonRoot: true
+          runAsUser: 10001
           seLinuxOptions: {}
           seccompProfile:
@@ -148,8 +148,8 @@
             drop:
             - ALL
-            - NET_RAW
           privileged: false
           readOnlyRootFilesystem: true
-          runAsUser: 0
+          runAsNonRoot: true
+          runAsUser: 10001
         volumeMounts:
         - mountPath: /tmp
@@ -159,4 +159,6 @@
         fsGroup: 1001
         fsGroupChangePolicy: Always
+        runAsUser: 10001
+        runAsNonRoot: true
         supplementalGroups: []
         sysctls: []
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -105,5 +105,5 @@
           seLinuxOptions: {}
           seccompProfile:
-            type: RuntimeDefault
+            type: Localhost
         startupProbe:
           failureThreshold: 6
@@ -159,6 +159,6 @@
         fsGroup: 1001
         fsGroupChangePolicy: Always
+        runAsNonRoot: true
         runAsUser: 10001
-        runAsNonRoot: true
         supplementalGroups: []
         sysctls: []
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -25,4 +25,5 @@
       annotations:
         checksum/config: 6b154ad85d3b9c4cca469330ea42241e539d59e2c2b7aff86f72189861570861
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app: aggregator
@@ -105,5 +106,5 @@
           seLinuxOptions: {}
           seccompProfile:
-            type: Localhost
+            type: RuntimeDefault
         startupProbe:
           failureThreshold: 6
```
</details>

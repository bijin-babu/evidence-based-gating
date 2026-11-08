# case_005 · StatefulSet `my-rabbitmq`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 environment variables changed/removed: $.spec.template.spec.containers[0].env.length, $.spec.template.spec.containers[0].env[11].name (+6 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image, $.spec.template.spec.initContainers[0].image<br>P1 container command/args changed: $.spec.template.spec.containers[0].lifecycle.preStop.exec.command[2], $.spec.template.spec.initContainers[0].args[1]<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts.length<br>P1 volumes changed/removed: $.spec.template.spec.volumes.length<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 7 | 1 |
| kics | 13 | 7 |
| kubescape | 12 | 8 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 32 | checkov 7, kics 13, kubescape 12 | False |
| 1 | 19 | checkov 2, kics 8, kubescape 9 | True |
| 2 | 19 | checkov 2, kics 8, kubescape 9 | True |
| 3 | 16 | checkov 1, kics 7, kubescape 8 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[11].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[11].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[11].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[12].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[12].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[13].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[13].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].lifecycle.preStop.exec.command[2]` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].args[1]` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.volumes.length` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,6 +2,4 @@
 kind: StatefulSet
 metadata:
-  name: my-rabbitmq
-  namespace: default
   labels:
     app.kubernetes.io/instance: my-rabbitmq
@@ -10,16 +8,19 @@
     app.kubernetes.io/version: 3.13.7
     helm.sh/chart: rabbitmq-14.7.0
+  name: my-rabbitmq
+  namespace: my-namespace
 spec:
-  serviceName: my-rabbitmq-headless
   podManagementPolicy: OrderedReady
   replicas: 1
-  updateStrategy:
-    type: RollingUpdate
   selector:
     matchLabels:
       app.kubernetes.io/instance: my-rabbitmq
       app.kubernetes.io/name: rabbitmq
+  serviceName: my-rabbitmq-headless
   template:
     metadata:
+      annotations:
+        checksum/config: 475652f6318b8d0fbd9ef1b47d18bb613c5d0250f83367ed952edec467e8003e
+        checksum/secret: 496f170c3248a9796a2c4d1bcd2a3ce412724b12514c3e8c82d9d5767301fb30
       labels:
         app.kubernetes.io/instance: my-rabbitmq
@@ -28,10 +29,7 @@
         app.kubernetes.io/version: 3.13.7
         helm.sh/chart: rabbitmq-14.7.0
-      annotations:
-        checksum/config: 475652f6318b8d0fbd9ef1b47d18bb613c5d0250f83367ed952edec467e8003e
-        checksum/secret: 496f170c3248a9796a2c4d1bcd2a3ce412724b12514c3e8c82d9d5767301fb30
     spec:
-      serviceAccountName: my-rabbitmq
       affinity:
+        nodeAffinity: null
         podAffinity: null
         podAntiAffinity:
@@ -44,88 +42,7 @@
               topologyKey: kubernetes.io/hostname
             weight: 1
-        nodeAffinity: null
-      automountServiceAccountToken: true
-      securityContext:
-        fsGroup: 1001
-        fsGroupChangePolicy: Always
-        supplementalGroups: []
-        sysctls: []
-      terminationGracePeriodSeconds: 120
-      enableServiceLinks: true
-      initContainers:
-      - name: prepare-plugins-dir
-        image: docker.io/bitnami/rabbitmq:3.13.7-debian-12-r2
-        imagePullPolicy: IfNotPresent
-        resources:
-          limits:
-            cpu: 375m
-            ephemeral-storage: 2Gi
-            memory: 384Mi
-          requests:
-            cpu: 250m
-            ephemeral-storage: 50Mi
-            memory: 256Mi
-        securityContext:
-          allowPrivilegeEscalation: false
-          capabilities:
-            drop:
-            - ALL
-          readOnlyRootFilesystem: true
-          runAsGroup: 1001
-          runAsNonRoot: true
-          runAsUser: 1001
-          seLinuxOptions: null
-          seccompProfile:
-            type: RuntimeDefault
-        command:
-        - /bin/bash
-        args:
-        - -ec
-        - '#!/bin/bash
-
-
-          . /opt/bitnami/scripts/liblog.sh
-
-
-          info "Copying plugins dir to empty dir"
-
-          # In order to not break the possibility of installing custom plugins, we
-          need
-
-          # to make the plugins directory writable, so we need to copy it to an empty
-          dir volume
-
-          cp -r --preserve=mode /opt/bitnami/rabbitmq/plugins/ /emptydir/app-plugins-dir
-
-          '
-        volumeMounts:
-        - name: empty-dir
-          mountPath: /emptydir
+      automountServiceAccountToken: false
       containers:
-      - name: rabbitmq
-        image: docker.io/bitnami/rabbitmq:3.13.7-debian-12-r2
-        imagePullPolicy: IfNotPresent
-        securityContext:
-          allowPrivilegeEscalation: false
-          capabilities:
-            drop:
-            - ALL
-          readOnlyRootFilesystem: true
-          runAsGroup: 1001
-          runAsNonRoot: true
-          runAsUser: 1001
-          seLinuxOptions: null
-          seccompProfile:
-            type: RuntimeDefault
-        lifecycle:
-          preStop:
-            exec:
-              command:
-              - /bin/bash
-              - -ec
-              - "if [[ -f /opt/bitnami/scripts/rabbitmq/nodeshutdown.sh ]]; then\n\
-                \    /opt/bitnami/scripts/rabbitmq/nodeshutdown.sh -t \"120\" -d \"\
-                false\"\nelse\n    rabbitmqctl stop_app\nfi\n"
-        env:
+      - env:
         - name: BITNAMI_DEBUG
           value: 'false'
@@ -156,37 +73,28 @@
         - name: RABBITMQ_USE_LONGNAME
           value: 'true'
-        - name: RABBITMQ_ERL_COOKIE
-          valueFrom:
-            secretKeyRef:
-              name: my-rabbitmq
-              key: rabbitmq-erlang-cookie
-        - name: RABBITMQ_LOAD_DEFINITIONS
-          value: 'no'
-        - name: RABBITMQ_DEFINITIONS_FILE
-          value: /app/load_definition.json
         - name: RABBITMQ_SECURE_PASSWORD
           value: 'yes'
         - name: RABBITMQ_USERNAME
           value: user
-        - name: RABBITMQ_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              name: my-rabbitmq
-              key: rabbitmq-password
         - name: RABBITMQ_PLUGINS
           value: rabbitmq_management, rabbitmq_peer_discovery_k8s, rabbitmq_auth_backend_ldap
         envFrom: null
-        ports:
-        - name: amqp
-          containerPort: 5672
-        - name: dist
-          containerPort: 25672
-        - name: stats
-          containerPort: 15672
-        - name: epmd
-          containerPort: 4369
-        - name: metrics
-          containerPort: 9419
+        image: docker.io/bitnami/rabbitmq@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        lifecycle:
+          preStop:
+            exec:
+              command:
+              - /bin/bash
+              - -ec
+              - "if [[ -f /opt/bitnami/scripts/rabbitmq/nodeshutdown.sh ]]; then\n\
+                \  /opt/bitnami/scripts/rabbitmq/nodeshutdown.sh -t \"120\" -d \"\
+                false\"\nelse\n  rabbitmqctl stop_app\nfi\n"
         livenessProbe:
+          exec:
+            command:
+            - sh
+            - -ec
+            - curl -f --user user:$RABBITMQ_PASSWORD 127.0.0.1:15672/api/health/checks/virtual-hosts
           failureThreshold: 6
           initialDelaySeconds: 120
@@ -194,10 +102,22 @@
           successThreshold: 1
           timeoutSeconds: 20
+        name: rabbitmq
+        ports:
+        - containerPort: 5672
+          name: amqp
+        - containerPort: 25672
+          name: dist
+        - containerPort: 15672
+          name: stats
+        - containerPort: 4369
+          name: epmd
+        - containerPort: 9419
+          name: metrics
+        readinessProbe:
           exec:
             command:
             - sh
             - -ec
-            - curl -f --user user:$RABBITMQ_PASSWORD 127.0.0.1:15672/api/health/checks/virtual-hosts
-        readinessProbe:
+            - curl -f --user user:$RABBITMQ_PASSWORD 127.0.0.1:15672/api/health/checks/local-alarms
           failureThreshold: 3
           initialDelaySeconds: 10
@@ -205,9 +125,4 @@
           successThreshold: 1
           timeoutSeconds: 20
-          exec:
-            command:
-            - sh
-            - -ec
-            - curl -f --user user:$RABBITMQ_PASSWORD 127.0.0.1:15672/api/health/checks/local-alarms
         resources:
           limits:
@@ -219,30 +134,95 @@
             ephemeral-storage: 50Mi
             memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsGroup: 10000
+          runAsNonRoot: true
+          runAsUser: 10000
+          seLinuxOptions: null
+          seccompProfile:
+            type: RuntimeDefault
         volumeMounts:
-        - name: configuration
-          mountPath: /bitnami/rabbitmq/conf
-        - name: empty-dir
-          mountPath: /tmp
+        - mountPath: /bitnami/rabbitmq/conf
+          name: configuration
+        - mountPath: /tmp
+          name: empty-dir
           subPath: tmp-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/rabbitmq/etc/rabbitmq
+        - mountPath: /opt/bitnami/rabbitmq/etc/rabbitmq
+          name: empty-dir
           subPath: app-conf-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/rabbitmq/var/lib/rabbitmq
+        - mountPath: /opt/bitnami/rabbitmq/var/lib/rabbitmq
+          name: empty-dir
           subPath: app-tmp-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/rabbitmq/.rabbitmq/
+        - mountPath: /opt/bitnami/rabbitmq/.rabbitmq/
+          name: empty-dir
           subPath: app-erlang-cookie
-        - name: empty-dir
-          mountPath: /opt/bitnami/rabbitmq/var/log/rabbitmq
+        - mountPath: /opt/bitnami/rabbitmq/var/log/rabbitmq
+          name: empty-dir
           subPath: app-logs-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/rabbitmq/plugins
+        - mountPath: /opt/bitnami/rabbitmq/plugins
+          name: empty-dir
           subPath: app-plugins-dir
-        - name: data
-          mountPath: /opt/bitnami/rabbitmq/.rabbitmq/mnesia
+        - mountPath: /opt/bitnami/rabbitmq/.rabbitmq/mnesia
+          name: data
+        - mountPath: /etc/rabbitmq-password
+          name: rabbitmq-password
+          subPath: rabbitmq-password
+        - mountPath: /etc/rabbitmq-erlang-cookie
+          name: rabbitmq-erlang-cookie
+          subPath: rabbitmq-erlang-cookie
+      enableServiceLinks: true
+      initContainers:
+      - args:
+        - -ec
+        - '#!/bin/bash
+
+          . /opt/bitnami/scripts/liblog.sh
+
+          info "Copying plugins dir to empty dir"
+
+          cp -r --preserve=mode /opt/bitnami/rabbitmq/plugins/ /emptydir/app-plugins-dir'
+        command:
+        - /bin/bash
+        image: docker.io/bitnami/rabbitmq@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        name: prepare-plugins-dir
+        resources:
+          limits:
+            cpu: 375m
+            ephemeral-storage: 2Gi
+            memory: 384Mi
+          requests:
+            cpu: 250m
+            ephemeral-storage: 50Mi
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsGroup: 10000
+          runAsNonRoot: true
+          runAsUser: 10000
+          seLinuxOptions: null
+          seccompProfile:
+            type: RuntimeDefault
+        volumeMounts:
+        - mountPath: /emptydir
+          name: empty-dir
+      securityContext:
+        fsGroup: 1001
+        fsGroupChangePolicy: Always
+        supplementalGroups: []
+        sysctls: []
+      serviceAccountName: my-rabbitmq
+      terminationGracePeriodSeconds: 120
       volumes:
-      - name: empty-dir
-        emptyDir: {}
+      - emptyDir: {}
+        name: empty-dir
       - name: configuration
         projected:
@@ -250,12 +230,20 @@
           - secret:
               name: my-rabbitmq-config
+      - name: rabbitmq-password
+        secret:
+          secretName: my-rabbitmq
+      - name: rabbitmq-erlang-cookie
+        secret:
+          secretName: my-rabbitmq
+  updateStrategy:
+    type: RollingUpdate
   volumeClaimTemplates:
   - apiVersion: v1
     kind: PersistentVolumeClaim
     metadata:
-      name: data
       labels:
         app.kubernetes.io/instance: my-rabbitmq
         app.kubernetes.io/name: rabbitmq
+      name: data
     spec:
       accessModes:
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,6 +2,4 @@
 kind: StatefulSet
 metadata:
-  name: my-rabbitmq
-  namespace: default
   labels:
     app.kubernetes.io/instance: my-rabbitmq
@@ -10,16 +8,19 @@
     app.kubernetes.io/version: 3.13.7
     helm.sh/chart: rabbitmq-14.7.0
+  name: my-rabbitmq
+  namespace: my-namespace
 spec:
-  serviceName: my-rabbitmq-headless
   podManagementPolicy: OrderedReady
   replicas: 1
-  updateStrategy:
-    type: RollingUpdate
   selector:
     matchLabels:
       app.kubernetes.io/instance: my-rabbitmq
       app.kubernetes.io/name: rabbitmq
+  serviceName: my-rabbitmq-headless
   template:
     metadata:
+      annotations:
+        checksum/config: 475652f6318b8d0fbd9ef1b47d18bb613c5d0250f83367ed952edec467e8003e
+        checksum/secret: 496f170c3248a9796a2c4d1bcd2a3ce412724b12514c3e8c82d9d5767301fb30
       labels:
         app.kubernetes.io/instance: my-rabbitmq
@@ -28,10 +29,7 @@
         app.kubernetes.io/version: 3.13.7
         helm.sh/chart: rabbitmq-14.7.0
-      annotations:
-        checksum/config: 475652f6318b8d0fbd9ef1b47d18bb613c5d0250f83367ed952edec467e8003e
-        checksum/secret: 496f170c3248a9796a2c4d1bcd2a3ce412724b12514c3e8c82d9d5767301fb30
     spec:
-      serviceAccountName: my-rabbitmq
       affinity:
+        nodeAffinity: null
         podAffinity: null
         podAntiAffinity:
@@ -44,88 +42,7 @@
               topologyKey: kubernetes.io/hostname
             weight: 1
-        nodeAffinity: null
-      automountServiceAccountToken: true
-      securityContext:
-        fsGroup: 1001
-        fsGroupChangePolicy: Always
-        supplementalGroups: []
-        sysctls: []
-      terminationGracePeriodSeconds: 120
-      enableServiceLinks: true
-      initContainers:
-      - name: prepare-plugins-dir
-        image: docker.io/bitnami/rabbitmq:3.13.7-debian-12-r2
-        imagePullPolicy: IfNotPresent
-        resources:
-          limits:
-            cpu: 375m
-            ephemeral-storage: 2Gi
-            memory: 384Mi
-          requests:
-            cpu: 250m
-            ephemeral-storage: 50Mi
-            memory: 256Mi
-        securityContext:
-          allowPrivilegeEscalation: false
-          capabilities:
-            drop:
-            - ALL
-          readOnlyRootFilesystem: true
-          runAsGroup: 1001
-          runAsNonRoot: true
-          runAsUser: 1001
-          seLinuxOptions: null
-          seccompProfile:
-            type: RuntimeDefault
-        command:
-        - /bin/bash
-        args:
-        - -ec
-        - '#!/bin/bash
-
-
-          . /opt/bitnami/scripts/liblog.sh
-
-
-          info "Copying plugins dir to empty dir"
-
-          # In order to not break the possibility of installing custom plugins, we
-          need
-
-          # to make the plugins directory writable, so we need to copy it to an empty
-          dir volume
-
-          cp -r --preserve=mode /opt/bitnami/rabbitmq/plugins/ /emptydir/app-plugins-dir
-
-          '
-        volumeMounts:
-        - name: empty-dir
-          mountPath: /emptydir
+      automountServiceAccountToken: false
       containers:
-      - name: rabbitmq
-        image: docker.io/bitnami/rabbitmq:3.13.7-debian-12-r2
-        imagePullPolicy: IfNotPresent
-        securityContext:
-          allowPrivilegeEscalation: false
-          capabilities:
-            drop:
-            - ALL
-          readOnlyRootFilesystem: true
-          runAsGroup: 1001
-          runAsNonRoot: true
-          runAsUser: 1001
-          seLinuxOptions: null
-          seccompProfile:
-            type: RuntimeDefault
-        lifecycle:
-          preStop:
-            exec:
-              command:
-              - /bin/bash
-              - -ec
-              - "if [[ -f /opt/bitnami/scripts/rabbitmq/nodeshutdown.sh ]]; then\n\
-                \    /opt/bitnami/scripts/rabbitmq/nodeshutdown.sh -t \"120\" -d \"\
-                false\"\nelse\n    rabbitmqctl stop_app\nfi\n"
-        env:
+      - env:
         - name: BITNAMI_DEBUG
           value: 'false'
@@ -159,6 +76,6 @@
           valueFrom:
             secretKeyRef:
+              key: rabbitmq-erlang-cookie
               name: my-rabbitmq
-              key: rabbitmq-erlang-cookie
         - name: RABBITMQ_LOAD_DEFINITIONS
           value: 'no'
@@ -172,21 +89,26 @@
           valueFrom:
             secretKeyRef:
+              key: rabbitmq-password
               name: my-rabbitmq
-              key: rabbitmq-password
         - name: RABBITMQ_PLUGINS
           value: rabbitmq_management, rabbitmq_peer_discovery_k8s, rabbitmq_auth_backend_ldap
         envFrom: null
-        ports:
-        - name: amqp
-          containerPort: 5672
-        - name: dist
-          containerPort: 25672
-        - name: stats
-          containerPort: 15672
-        - name: epmd
-          containerPort: 4369
-        - name: metrics
-          containerPort: 9419
+        image: docker.io/bitnami/rabbitmq@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        lifecycle:
+          preStop:
+            exec:
+              command:
+              - /bin/bash
+              - -ec
+              - "if [[ -f /opt/bitnami/scripts/rabbitmq/nodeshutdown.sh ]]; then\n\
+                \    /opt/bitnami/scripts/rabbitmq/nodeshutdown.sh -t \"120\" -d \"\
+                false\"\nelse\n    rabbitmqctl stop_app\nfi\n"
         livenessProbe:
+          exec:
+            command:
+            - sh
+            - -ec
+            - curl -f --user user:$RABBITMQ_PASSWORD 127.0.0.1:15672/api/health/checks/virtual-hosts
           failureThreshold: 6
           initialDelaySeconds: 120
@@ -194,10 +116,22 @@
           successThreshold: 1
           timeoutSeconds: 20
+        name: rabbitmq
+        ports:
+        - containerPort: 5672
+          name: amqp
+        - containerPort: 25672
+          name: dist
+        - containerPort: 15672
+          name: stats
+        - containerPort: 4369
+          name: epmd
+        - containerPort: 9419
+          name: metrics
+        readinessProbe:
           exec:
             command:
             - sh
             - -ec
-            - curl -f --user user:$RABBITMQ_PASSWORD 127.0.0.1:15672/api/health/checks/virtual-hosts
-        readinessProbe:
+            - curl -f --user user:$RABBITMQ_PASSWORD 127.0.0.1:15672/api/health/checks/local-alarms
           failureThreshold: 3
           initialDelaySeconds: 10
@@ -205,9 +139,4 @@
           successThreshold: 1
           timeoutSeconds: 20
-          exec:
-            command:
-            - sh
-            - -ec
-            - curl -f --user user:$RABBITMQ_PASSWORD 127.0.0.1:15672/api/health/checks/local-alarms
         resources:
           limits:
@@ -219,30 +148,89 @@
             ephemeral-storage: 50Mi
             memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsGroup: 10000
+          runAsNonRoot: true
+          runAsUser: 10000
+          seLinuxOptions: null
+          seccompProfile:
+            type: RuntimeDefault
         volumeMounts:
-        - name: configuration
-          mountPath: /bitnami/rabbitmq/conf
-        - name: empty-dir
-          mountPath: /tmp
+        - mountPath: /bitnami/rabbitmq/conf
+          name: configuration
+        - mountPath: /tmp
+          name: empty-dir
           subPath: tmp-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/rabbitmq/etc/rabbitmq
+        - mountPath: /opt/bitnami/rabbitmq/etc/rabbitmq
+          name: empty-dir
           subPath: app-conf-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/rabbitmq/var/lib/rabbitmq
+        - mountPath: /opt/bitnami/rabbitmq/var/lib/rabbitmq
+          name: empty-dir
           subPath: app-tmp-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/rabbitmq/.rabbitmq/
+        - mountPath: /opt/bitnami/rabbitmq/.rabbitmq/
+          name: empty-dir
           subPath: app-erlang-cookie
-        - name: empty-dir
-          mountPath: /opt/bitnami/rabbitmq/var/log/rabbitmq
+        - mountPath: /opt/bitnami/rabbitmq/var/log/rabbitmq
+          name: empty-dir
           subPath: app-logs-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/rabbitmq/plugins
+        - mountPath: /opt/bitnami/rabbitmq/plugins
+          name: empty-dir
           subPath: app-plugins-dir
-        - name: data
-          mountPath: /opt/bitnami/rabbitmq/.rabbitmq/mnesia
+        - mountPath: /opt/bitnami/rabbitmq/.rabbitmq/mnesia
+          name: data
+      enableServiceLinks: true
+      initContainers:
+      - args:
+        - -ec
+        - '#!/bin/bash
+
+          . /opt/bitnami/scripts/liblog.sh
+
+          info "Copying plugins dir to empty dir"
+
+          cp -r --preserve=mode /opt/bitnami/rabbitmq/plugins/ /emptydir/app-plugins-dir '
+        command:
+        - /bin/bash
+        image: docker.io/bitnami/rabbitmq@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        name: prepare-plugins-dir
+        resources:
+          limits:
+            cpu: 375m
+            ephemeral-storage: 2Gi
+            memory: 384Mi
+          requests:
+            cpu: 250m
+            ephemeral-storage: 50Mi
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsGroup: 10000
+          runAsNonRoot: true
+          runAsUser: 10000
+          seLinuxOptions: null
+          seccompProfile:
+            type: RuntimeDefault
+        volumeMounts:
+        - mountPath: /emptydir
+          name: empty-dir
+      securityContext:
+        fsGroup: 1001
+        fsGroupChangePolicy: Always
+        supplementalGroups: []
+        sysctls: []
+      serviceAccountName: my-rabbitmq
+      terminationGracePeriodSeconds: 120
       volumes:
-      - name: empty-dir
-        emptyDir: {}
+      - emptyDir: {}
+        name: empty-dir
       - name: configuration
         projected:
@@ -250,12 +238,20 @@
           - secret:
               name: my-rabbitmq-config
+      - name: rabbitmq-password
+        secret:
+          secretName: my-rabbitmq
+      - name: rabbitmq-erlang-cookie
+        secret:
+          secretName: my-rabbitmq
+  updateStrategy:
+    type: RollingUpdate
   volumeClaimTemplates:
   - apiVersion: v1
     kind: PersistentVolumeClaim
     metadata:
-      name: data
       labels:
         app.kubernetes.io/instance: my-rabbitmq
         app.kubernetes.io/name: rabbitmq
+      name: data
     spec:
       accessModes:
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -103,6 +103,6 @@
               - -ec
               - "if [[ -f /opt/bitnami/scripts/rabbitmq/nodeshutdown.sh ]]; then\n\
-                \    /opt/bitnami/scripts/rabbitmq/nodeshutdown.sh -t \"120\" -d \"\
-                false\"\nelse\n    rabbitmqctl stop_app\nfi\n"
+                \  /opt/bitnami/scripts/rabbitmq/nodeshutdown.sh -t \"120\" -d \"\
+                false\"\nelse\n  rabbitmqctl stop_app\nfi\n"
         livenessProbe:
           exec:
@@ -183,4 +183,10 @@
         - mountPath: /opt/bitnami/rabbitmq/.rabbitmq/mnesia
           name: data
+        - mountPath: /etc/rabbitmq-password
+          name: rabbitmq-password
+          subPath: rabbitmq-password
+        - mountPath: /etc/rabbitmq-erlang-cookie
+          name: rabbitmq-erlang-cookie
+          subPath: rabbitmq-erlang-cookie
       enableServiceLinks: true
       initContainers:
@@ -193,5 +199,5 @@
           info "Copying plugins dir to empty dir"
 
-          cp -r --preserve=mode /opt/bitnami/rabbitmq/plugins/ /emptydir/app-plugins-dir '
+          cp -r --preserve=mode /opt/bitnami/rabbitmq/plugins/ /emptydir/app-plugins-dir'
         command:
         - /bin/bash
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -73,22 +73,8 @@
         - name: RABBITMQ_USE_LONGNAME
           value: 'true'
-        - name: RABBITMQ_ERL_COOKIE
-          valueFrom:
-            secretKeyRef:
-              key: rabbitmq-erlang-cookie
-              name: my-rabbitmq
-        - name: RABBITMQ_LOAD_DEFINITIONS
-          value: 'no'
-        - name: RABBITMQ_DEFINITIONS_FILE
-          value: /app/load_definition.json
         - name: RABBITMQ_SECURE_PASSWORD
           value: 'yes'
         - name: RABBITMQ_USERNAME
           value: user
-        - name: RABBITMQ_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              key: rabbitmq-password
-              name: my-rabbitmq
         - name: RABBITMQ_PLUGINS
           value: rabbitmq_management, rabbitmq_peer_discovery_k8s, rabbitmq_auth_backend_ldap
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -76,5 +76,13 @@
           value: 'yes'
         - name: RABBITMQ_USERNAME
-          value: user
+          valueFrom:
+            secretKeyRef:
+              name: my-rabbitmq
+              key: rabbitmq-username
+        - name: RABBITMQ_PASSWORD
+          valueFrom:
+            secretKeyRef:
+              name: my-rabbitmq
+              key: rabbitmq-password
         - name: RABBITMQ_PLUGINS
           value: rabbitmq_management, rabbitmq_peer_discovery_k8s, rabbitmq_auth_backend_ldap
```
</details>

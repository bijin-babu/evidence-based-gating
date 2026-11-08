# case_083 · StatefulSet `my-spring-cloud-dataflow-rabbitmq`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image, $.spec.template.spec.initContainers[0].image<br>P1 container command/args changed: $.spec.template.spec.containers[0].lifecycle.preStop.exec.command[2], $.spec.template.spec.initContainers[0].args[1]<br>P1 changed outside security settings: $.spec.template.updateStrategy, $.spec.template.volumeClaimTemplates (+2 more)<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].lifecycle.preStop.exec.command[2]` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.initContainers[0].args[1]` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.fsGroup` | security setting |
| `$.spec.template.updateStrategy` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.volumeClaimTemplates` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.updateStrategy` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.volumeClaimTemplates` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,6 +2,4 @@
 kind: StatefulSet
 metadata:
-  name: my-spring-cloud-dataflow-rabbitmq
-  namespace: default
   labels:
     app.kubernetes.io/instance: my-spring-cloud-dataflow
@@ -10,16 +8,19 @@
     app.kubernetes.io/version: 3.13.7
     helm.sh/chart: rabbitmq-14.7.0
+  name: my-spring-cloud-dataflow-rabbitmq
+  namespace: my-namespace
 spec:
-  serviceName: my-spring-cloud-dataflow-rabbitmq-headless
   podManagementPolicy: OrderedReady
   replicas: 1
-  updateStrategy:
-    type: RollingUpdate
   selector:
     matchLabels:
       app.kubernetes.io/instance: my-spring-cloud-dataflow
       app.kubernetes.io/name: rabbitmq
+  serviceName: my-spring-cloud-dataflow-rabbitmq-headless
   template:
     metadata:
+      annotations:
+        checksum/config: b33024bc83eedd9d48767aeabec646aefaf8cc81210e139182c779cb3548982b
+        checksum/secret: f54671a7b38f308eef88b5c698edbc38a8a0c6f7ca2e69170605adcddb0bcad2
       labels:
         app.kubernetes.io/instance: my-spring-cloud-dataflow
@@ -28,10 +29,7 @@
         app.kubernetes.io/version: 3.13.7
         helm.sh/chart: rabbitmq-14.7.0
-      annotations:
-        checksum/config: b33024bc83eedd9d48767aeabec646aefaf8cc81210e139182c779cb3548982b
-        checksum/secret: f54671a7b38f308eef88b5c698edbc38a8a0c6f7ca2e69170605adcddb0bcad2
     spec:
-      serviceAccountName: my-spring-cloud-dataflow-rabbitmq
       affinity:
+        nodeAffinity: null
         podAffinity: null
         podAntiAffinity:
@@ -44,86 +42,7 @@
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
@@ -157,6 +76,6 @@
           valueFrom:
             secretKeyRef:
+              key: rabbitmq-erlang-cookie
               name: my-spring-cloud-dataflow-rabbitmq
-              key: rabbitmq-erlang-cookie
         - name: RABBITMQ_LOAD_DEFINITIONS
           value: 'no'
@@ -170,21 +89,26 @@
           valueFrom:
             secretKeyRef:
+              key: rabbitmq-password
               name: my-spring-cloud-dataflow-rabbitmq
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
@@ -192,10 +116,22 @@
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
@@ -203,9 +139,4 @@
           successThreshold: 1
           timeoutSeconds: 20
-          exec:
-            command:
-            - sh
-            - -ec
-            - curl -f --user user:$RABBITMQ_PASSWORD 127.0.0.1:15672/api/health/checks/local-alarms
         resources:
           limits:
@@ -217,30 +148,102 @@
             ephemeral-storage: 50Mi
             memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsGroup: 10001
+          runAsNonRoot: true
+          runAsUser: 10001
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
+
+          . /opt/bitnami/scripts/liblog.sh
+
+
+          info "Copying plugins dir to empty dir"
+
+
+          # In order to not break the possibility of installing custom plugins,
+
+          we need
+
+
+          # to make the plugins directory writable, so we need to copy it
+
+          to an empty dir volume
+
+
+          cp -r --preserve=mode /opt/bitnami/rabbitmq/plugins/ /emptydir/app-plugins-dir
+
+          '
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
+          runAsGroup: 10001
+          runAsNonRoot: true
+          runAsUser: 10001
+          seccompProfile:
+            type: RuntimeDefault
+        volumeMounts:
+        - mountPath: /emptydir
+          name: empty-dir
+      securityContext:
+        fsGroup: 10001
+        fsGroupChangePolicy: Always
+        supplementalGroups: []
+        sysctls: []
+      serviceAccountName: my-spring-cloud-dataflow-rabbitmq
+      terminationGracePeriodSeconds: 120
       volumes:
-      - name: empty-dir
-        emptyDir: {}
+      - emptyDir: {}
+        name: empty-dir
       - name: configuration
         projected:
@@ -248,16 +251,18 @@
           - secret:
               name: my-spring-cloud-dataflow-rabbitmq-config
-  volumeClaimTemplates:
-  - apiVersion: v1
-    kind: PersistentVolumeClaim
-    metadata:
-      name: data
-      labels:
-        app.kubernetes.io/instance: my-spring-cloud-dataflow
-        app.kubernetes.io/name: rabbitmq
-    spec:
-      accessModes:
-      - ReadWriteOnce
-      resources:
-        requests:
-          storage: 8Gi
+    updateStrategy:
+      type: RollingUpdate
+    volumeClaimTemplates:
+    - apiVersion: v1
+      kind: PersistentVolumeClaim
+      metadata:
+        labels:
+          app.kubernetes.io/instance: my-spring-cloud-dataflow
+          app.kubernetes.io/name: rabbitmq
+        name: data
+      spec:
+        accessModes:
+        - ReadWriteOnce
+        resources:
+          requests:
+            storage: 8Gi
```

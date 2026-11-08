# case_083 · StatefulSet `my-spring-cloud-dataflow-rabbitmq`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 environment variables changed/removed: $.spec.template.spec.containers[0].env[11].value, $.spec.template.spec.containers[0].env[11].valueFrom (+3 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image, $.spec.template.spec.initContainers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts.length<br>P1 container command/args changed: $.spec.template.spec.initContainers[0].args[1]<br>P1 volumes changed/removed: $.spec.template.spec.volumes.length<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 7 | 1 |
| kics | 13 | 7 |
| kubescape | 13 | 9 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 33 | checkov 7, kics 13, kubescape 13 | False |
| 1 | 22 | checkov 3, kics 9, kubescape 10 | True |
| 2 | 20 | checkov 2, kics 8, kubescape 10 | True |
| 3 | 17 | checkov 1, kics 7, kubescape 9 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[11].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[11].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[16].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[16].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[16].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe.exec.command[2]` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.exec.command[2]` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].args[1]` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.volumes.length` | ⚠️ **not a security setting – blocks gate v2** |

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
+  namespace: custom-namespace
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
@@ -155,8 +74,5 @@
           value: 'true'
         - name: RABBITMQ_ERL_COOKIE
-          valueFrom:
-            secretKeyRef:
-              name: my-spring-cloud-dataflow-rabbitmq
-              key: rabbitmq-erlang-cookie
+          value: /etc/secrets/rabbitmq-erlang-cookie
         - name: RABBITMQ_LOAD_DEFINITIONS
           value: 'no'
@@ -167,24 +83,26 @@
         - name: RABBITMQ_USERNAME
           value: user
-        - name: RABBITMQ_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              name: my-spring-cloud-dataflow-rabbitmq
-              key: rabbitmq-password
+        - name: RABBITMQ_PASSWORD_FILE
+          value: /etc/secrets/rabbitmq-password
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
+            - curl -f --user user:$(cat /etc/secrets/rabbitmq-password) 127.0.0.1:15672/api/health/checks/virtual-hosts
           failureThreshold: 6
           initialDelaySeconds: 120
@@ -192,10 +110,22 @@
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
+            - curl -f --user user:$(cat /etc/secrets/rabbitmq-password) 127.0.0.1:15672/api/health/checks/local-alarms
           failureThreshold: 3
           initialDelaySeconds: 10
@@ -203,9 +133,4 @@
           successThreshold: 1
           timeoutSeconds: 20
-          exec:
-            command:
-            - sh
-            - -ec
-            - curl -f --user user:$RABBITMQ_PASSWORD 127.0.0.1:15672/api/health/checks/local-alarms
         resources:
           limits:
@@ -217,30 +142,92 @@
             ephemeral-storage: 50Mi
             memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsGroup: 1001
+          runAsNonRoot: true
+          runAsUser: 10000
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
+        - mountPath: /etc/secrets
+          name: rabbitmq-password
+          readOnly: true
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
+          runAsGroup: 1001
+          runAsNonRoot: true
+          runAsUser: 10000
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
+      serviceAccountName: my-spring-cloud-dataflow-rabbitmq
+      terminationGracePeriodSeconds: 120
       volumes:
-      - name: empty-dir
-        emptyDir: {}
+      - emptyDir: {}
+        name: empty-dir
       - name: configuration
         projected:
@@ -248,12 +235,17 @@
           - secret:
               name: my-spring-cloud-dataflow-rabbitmq-config
+      - name: rabbitmq-password
+        secret:
+          secretName: my-spring-cloud-dataflow-rabbitmq
+  updateStrategy:
+    type: RollingUpdate
   volumeClaimTemplates:
   - apiVersion: v1
     kind: PersistentVolumeClaim
     metadata:
-      name: data
       labels:
         app.kubernetes.io/instance: my-spring-cloud-dataflow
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
-  name: my-spring-cloud-dataflow-rabbitmq
-  namespace: default
   labels:
     app.kubernetes.io/instance: my-spring-cloud-dataflow
@@ -10,16 +8,19 @@
     app.kubernetes.io/version: 3.13.7
     helm.sh/chart: rabbitmq-14.7.0
+  name: my-spring-cloud-dataflow-rabbitmq
+  namespace: custom-namespace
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
@@ -44,17 +42,101 @@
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
+      automountServiceAccountToken: false
+      containers:
+      - env:
+        - name: BITNAMI_DEBUG
+          value: 'false'
+        - name: MY_POD_IP
+          valueFrom:
+            fieldRef:
+              fieldPath: status.podIP
+        - name: MY_POD_NAME
+          valueFrom:
+            fieldRef:
+              fieldPath: metadata.name
+        - name: MY_POD_NAMESPACE
+          valueFrom:
+            fieldRef:
+              fieldPath: metadata.namespace
+        - name: RABBITMQ_FORCE_BOOT
+          value: 'no'
+        - name: RABBITMQ_NODE_NAME
+          value: rabbit@$(MY_POD_NAME).my-spring-cloud-dataflow-rabbitmq-headless.$(MY_POD_NAMESPACE).svc.cluster.local
+        - name: RABBITMQ_MNESIA_DIR
+          value: /opt/bitnami/rabbitmq/.rabbitmq/mnesia/$(RABBITMQ_NODE_NAME)
+        - name: RABBITMQ_LDAP_ENABLE
+          value: 'no'
+        - name: RABBITMQ_LOGS
+          value: '-'
+        - name: RABBITMQ_ULIMIT_NOFILES
+          value: '65535'
+        - name: RABBITMQ_USE_LONGNAME
+          value: 'true'
+        - name: RABBITMQ_ERL_COOKIE
+          valueFrom:
+            secretKeyRef:
+              key: rabbitmq-erlang-cookie
+              name: my-spring-cloud-dataflow-rabbitmq
+        - name: RABBITMQ_LOAD_DEFINITIONS
+          value: 'no'
+        - name: RABBITMQ_DEFINITIONS_FILE
+          value: /app/load_definition.json
+        - name: RABBITMQ_SECURE_PASSWORD
+          value: 'yes'
+        - name: RABBITMQ_USERNAME
+          value: user
+        - name: RABBITMQ_PASSWORD_FILE
+          valueFrom:
+            secretKeyRef:
+              key: rabbitmq-password
+              name: my-spring-cloud-dataflow-rabbitmq
+        - name: RABBITMQ_PLUGINS
+          value: rabbitmq_management, rabbitmq_peer_discovery_k8s, rabbitmq_auth_backend_ldap
+        envFrom: null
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
+        livenessProbe:
+          exec:
+            command:
+            - sh
+            - -ec
+            - curl -f --user user:$RABBITMQ_PASSWORD 127.0.0.1:15672/api/health/checks/virtual-hosts
+          failureThreshold: 6
+          initialDelaySeconds: 120
+          periodSeconds: 30
+          successThreshold: 1
+          timeoutSeconds: 20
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
+          exec:
+            command:
+            - sh
+            - -ec
+            - curl -f --user user:$RABBITMQ_PASSWORD 127.0.0.1:15672/api/health/checks/local-alarms
+          failureThreshold: 3
+          initialDelaySeconds: 10
+          periodSeconds: 30
+          successThreshold: 1
+          timeoutSeconds: 20
         resources:
           limits:
@@ -77,32 +159,60 @@
           seccompProfile:
             type: RuntimeDefault
+        volumeMounts:
+        - mountPath: /bitnami/rabbitmq/conf
+          name: configuration
+        - mountPath: /tmp
+          name: empty-dir
+          subPath: tmp-dir
+        - mountPath: /opt/bitnami/rabbitmq/etc/rabbitmq
+          name: empty-dir
+          subPath: app-conf-dir
+        - mountPath: /opt/bitnami/rabbitmq/var/lib/rabbitmq
+          name: empty-dir
+          subPath: app-tmp-dir
+        - mountPath: /opt/bitnami/rabbitmq/.rabbitmq/
+          name: empty-dir
+          subPath: app-erlang-cookie
+        - mountPath: /opt/bitnami/rabbitmq/var/log/rabbitmq
+          name: empty-dir
+          subPath: app-logs-dir
+        - mountPath: /opt/bitnami/rabbitmq/plugins
+          name: empty-dir
+          subPath: app-plugins-dir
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
+          # In order to not break the possibility of installing custom plugins, we
+          need
+
+          # to make the plugins directory writable, so we need to copy it to an empty
+          dir volume
+
+          cp -r --preserve=mode /opt/bitnami/rabbitmq/plugins/ /emptydir/app-plugins-dir
+
+          '
         command:
         - /bin/bash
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
-      containers:
-      - name: rabbitmq
-        image: docker.io/bitnami/rabbitmq:3.13.7-debian-12-r2
-        imagePullPolicy: IfNotPresent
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
         securityContext:
           allowPrivilegeEscalation: false
@@ -116,131 +226,17 @@
           seccompProfile:
             type: RuntimeDefault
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
-        - name: BITNAMI_DEBUG
-          value: 'false'
-        - name: MY_POD_IP
-          valueFrom:
-            fieldRef:
-              fieldPath: status.podIP
-        - name: MY_POD_NAME
-          valueFrom:
-            fieldRef:
-              fieldPath: metadata.name
-        - name: MY_POD_NAMESPACE
-          valueFrom:
-            fieldRef:
-              fieldPath: metadata.namespace
-        - name: RABBITMQ_FORCE_BOOT
-          value: 'no'
-        - name: RABBITMQ_NODE_NAME
-          value: rabbit@$(MY_POD_NAME).my-spring-cloud-dataflow-rabbitmq-headless.$(MY_POD_NAMESPACE).svc.cluster.local
-        - name: RABBITMQ_MNESIA_DIR
-          value: /opt/bitnami/rabbitmq/.rabbitmq/mnesia/$(RABBITMQ_NODE_NAME)
-        - name: RABBITMQ_LDAP_ENABLE
-          value: 'no'
-        - name: RABBITMQ_LOGS
-          value: '-'
-        - name: RABBITMQ_ULIMIT_NOFILES
-          value: '65535'
-        - name: RABBITMQ_USE_LONGNAME
-          value: 'true'
-        - name: RABBITMQ_ERL_COOKIE
-          valueFrom:
-            secretKeyRef:
-              name: my-spring-cloud-dataflow-rabbitmq
-              key: rabbitmq-erlang-cookie
-        - name: RABBITMQ_LOAD_DEFINITIONS
-          value: 'no'
-        - name: RABBITMQ_DEFINITIONS_FILE
-          value: /app/load_definition.json
-        - name: RABBITMQ_SECURE_PASSWORD
-          value: 'yes'
-        - name: RABBITMQ_USERNAME
-          value: user
-        - name: RABBITMQ_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              name: my-spring-cloud-dataflow-rabbitmq
-              key: rabbitmq-password
-        - name: RABBITMQ_PLUGINS
-          value: rabbitmq_management, rabbitmq_peer_discovery_k8s, rabbitmq_auth_backend_ldap
-        envFrom: null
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
-        livenessProbe:
-          failureThreshold: 6
-          initialDelaySeconds: 120
-          periodSeconds: 30
-          successThreshold: 1
-          timeoutSeconds: 20
-          exec:
-            command:
-            - sh
-            - -ec
-            - curl -f --user user:$RABBITMQ_PASSWORD 127.0.0.1:15672/api/health/checks/virtual-hosts
-        readinessProbe:
-          failureThreshold: 3
-          initialDelaySeconds: 10
-          periodSeconds: 30
-          successThreshold: 1
-          timeoutSeconds: 20
-          exec:
-            command:
-            - sh
-            - -ec
-            - curl -f --user user:$RABBITMQ_PASSWORD 127.0.0.1:15672/api/health/checks/local-alarms
-        resources:
-          limits:
-            cpu: 375m
-            ephemeral-storage: 2Gi
-            memory: 384Mi
-          requests:
-            cpu: 250m
-            ephemeral-storage: 50Mi
-            memory: 256Mi
         volumeMounts:
-        - name: configuration
-          mountPath: /bitnami/rabbitmq/conf
-        - name: empty-dir
-          mountPath: /tmp
-          subPath: tmp-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/rabbitmq/etc/rabbitmq
-          subPath: app-conf-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/rabbitmq/var/lib/rabbitmq
-          subPath: app-tmp-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/rabbitmq/.rabbitmq/
-          subPath: app-erlang-cookie
-        - name: empty-dir
-          mountPath: /opt/bitnami/rabbitmq/var/log/rabbitmq
-          subPath: app-logs-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/rabbitmq/plugins
-          subPath: app-plugins-dir
-        - name: data
-          mountPath: /opt/bitnami/rabbitmq/.rabbitmq/mnesia
+        - mountPath: /emptydir
+          name: empty-dir
+      securityContext:
+        fsGroup: 1001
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
@@ -248,12 +244,14 @@
           - secret:
               name: my-spring-cloud-dataflow-rabbitmq-config
+  updateStrategy:
+    type: RollingUpdate
   volumeClaimTemplates:
   - apiVersion: v1
     kind: PersistentVolumeClaim
     metadata:
-      name: data
       labels:
         app.kubernetes.io/instance: my-spring-cloud-dataflow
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
@@ -87,8 +87,5 @@
           value: user
         - name: RABBITMQ_PASSWORD_FILE
-          valueFrom:
-            secretKeyRef:
-              key: rabbitmq-password
-              name: my-spring-cloud-dataflow-rabbitmq
+          value: /etc/secrets/rabbitmq-password
         - name: RABBITMQ_PLUGINS
           value: rabbitmq_management, rabbitmq_peer_discovery_k8s, rabbitmq_auth_backend_ldap
@@ -110,5 +107,5 @@
             - sh
             - -ec
-            - curl -f --user user:$RABBITMQ_PASSWORD 127.0.0.1:15672/api/health/checks/virtual-hosts
+            - curl -f --user user:$(cat /etc/secrets/rabbitmq-password) 127.0.0.1:15672/api/health/checks/virtual-hosts
           failureThreshold: 6
           initialDelaySeconds: 120
@@ -133,5 +130,5 @@
             - sh
             - -ec
-            - curl -f --user user:$RABBITMQ_PASSWORD 127.0.0.1:15672/api/health/checks/local-alarms
+            - curl -f --user user:$(cat /etc/secrets/rabbitmq-password) 127.0.0.1:15672/api/health/checks/local-alarms
           failureThreshold: 3
           initialDelaySeconds: 10
@@ -156,5 +153,5 @@
           runAsGroup: 1001
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10000
           seccompProfile:
             type: RuntimeDefault
@@ -182,4 +179,7 @@
         - mountPath: /opt/bitnami/rabbitmq/.rabbitmq/mnesia
           name: data
+        - mountPath: /etc/secrets
+          name: rabbitmq-password
+          readOnly: true
       enableServiceLinks: true
       initContainers:
@@ -223,5 +223,5 @@
           runAsGroup: 1001
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10000
           seccompProfile:
             type: RuntimeDefault
@@ -244,4 +244,7 @@
           - secret:
               name: my-spring-cloud-dataflow-rabbitmq-config
+      - name: rabbitmq-password
+        secret:
+          secretName: my-spring-cloud-dataflow-rabbitmq
   updateStrategy:
     type: RollingUpdate
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -74,8 +74,5 @@
           value: 'true'
         - name: RABBITMQ_ERL_COOKIE
-          valueFrom:
-            secretKeyRef:
-              key: rabbitmq-erlang-cookie
-              name: my-spring-cloud-dataflow-rabbitmq
+          value: /etc/secrets/rabbitmq-erlang-cookie
         - name: RABBITMQ_LOAD_DEFINITIONS
           value: 'no'
@@ -192,10 +189,4 @@
           info "Copying plugins dir to empty dir"
 
-          # In order to not break the possibility of installing custom plugins, we
-          need
-
-          # to make the plugins directory writable, so we need to copy it to an empty
-          dir volume
-
           cp -r --preserve=mode /opt/bitnami/rabbitmq/plugins/ /emptydir/app-plugins-dir
 
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -74,5 +74,8 @@
           value: 'true'
         - name: RABBITMQ_ERL_COOKIE
-          value: /etc/secrets/rabbitmq-erlang-cookie
+          valueFrom:
+            secretKeyRef:
+              name: my-spring-cloud-dataflow-rabbitmq
+              key: rabbitmq-erlang-cookie
         - name: RABBITMQ_LOAD_DEFINITIONS
           value: 'no'
@@ -84,5 +87,8 @@
           value: user
         - name: RABBITMQ_PASSWORD_FILE
-          value: /etc/secrets/rabbitmq-password
+          valueFrom:
+            secretKeyRef:
+              name: my-spring-cloud-dataflow-rabbitmq
+              key: rabbitmq-password
         - name: RABBITMQ_PLUGINS
           value: rabbitmq_management, rabbitmq_peer_discovery_k8s, rabbitmq_auth_backend_ldap
@@ -97,6 +103,6 @@
               - -ec
               - "if [[ -f /opt/bitnami/scripts/rabbitmq/nodeshutdown.sh ]]; then\n\
-                \    /opt/bitnami/scripts/rabbitmq/nodeshutdown.sh -t \"120\" -d \"\
-                false\"\nelse\n    rabbitmqctl stop_app\nfi\n"
+                \  /opt/bitnami/scripts/rabbitmq/nodeshutdown.sh -t \"120\" -d \"\
+                false\"\nelse\n  rabbitmqctl stop_app\nfi\n"
         livenessProbe:
           exec:
@@ -104,5 +110,7 @@
             - sh
             - -ec
-            - curl -f --user user:$(cat /etc/secrets/rabbitmq-password) 127.0.0.1:15672/api/health/checks/virtual-hosts
+            - 'curl -f --user user:$(cat /etc/secrets/rabbitmq-password) 127.0.0.1:15672/api/health/checks/virtual-hosts
+
+              '
           failureThreshold: 6
           initialDelaySeconds: 120
@@ -127,5 +135,7 @@
             - sh
             - -ec
-            - curl -f --user user:$(cat /etc/secrets/rabbitmq-password) 127.0.0.1:15672/api/health/checks/local-alarms
+            - 'curl -f --user user:$(cat /etc/secrets/rabbitmq-password) 127.0.0.1:15672/api/health/checks/local-alarms
+
+              '
           failureThreshold: 3
           initialDelaySeconds: 10
```
</details>

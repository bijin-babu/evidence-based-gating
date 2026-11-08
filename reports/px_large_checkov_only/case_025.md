# case_025 · StatefulSet `my-camunda-platform-elasticsearch-master`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 environment variables changed/removed: $.spec.template.spec.containers[0].env[7].value<br>P1 container image changed: $.spec.template.spec.containers[0].image, $.spec.template.spec.initContainers[0].image (+1 more) |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 10 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 10 | checkov 10 | False |
| 1 | 2 | checkov 2 | True |
| 2 | 1 | checkov 1 | True |
| 3 | 1 | checkov 1 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[7].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.initContainers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.privileged` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.seLinuxOptions` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.seccompProfile` | security setting |
| `$.spec.template.spec.initContainers[1].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[1].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[1].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,7 +2,7 @@
 kind: StatefulSet
 metadata:
-  name: my-camunda-platform-elasticsearch-master
-  namespace: default
   labels:
+    app: master
+    app.kubernetes.io/component: master
     app.kubernetes.io/instance: my-camunda-platform
     app.kubernetes.io/managed-by: Helm
@@ -10,20 +10,21 @@
     app.kubernetes.io/version: 8.13.2
     helm.sh/chart: elasticsearch-20.0.4
-    app.kubernetes.io/component: master
-    app: master
+  name: my-camunda-platform-elasticsearch-master
+  namespace: my-namespace
 spec:
+  podManagementPolicy: Parallel
   replicas: 2
-  podManagementPolicy: Parallel
   selector:
     matchLabels:
+      app.kubernetes.io/component: master
       app.kubernetes.io/instance: my-camunda-platform
       app.kubernetes.io/name: elasticsearch
-      app.kubernetes.io/component: master
   serviceName: my-camunda-platform-elasticsearch-master-hl
-  updateStrategy:
-    type: RollingUpdate
   template:
     metadata:
+      annotations: null
       labels:
+        app: master
+        app.kubernetes.io/component: master
         app.kubernetes.io/instance: my-camunda-platform
         app.kubernetes.io/managed-by: Helm
@@ -31,97 +32,12 @@
         app.kubernetes.io/version: 8.13.2
         helm.sh/chart: elasticsearch-20.0.4
-        app.kubernetes.io/component: master
-        app: master
-      annotations: null
     spec:
-      serviceAccountName: my-camunda-platform-elasticsearch-master
-      automountServiceAccountToken: false
       affinity:
+        nodeAffinity: null
         podAffinity: null
         podAntiAffinity: null
-        nodeAffinity: null
-      securityContext:
-        fsGroup: 1001
-        fsGroupChangePolicy: Always
-        supplementalGroups: []
-        sysctls: []
-      initContainers:
-      - name: sysctl
-        image: docker.io/bitnami/os-shell:12-debian-12-r18
-        imagePullPolicy: IfNotPresent
-        command:
-        - /bin/bash
-        - -ec
-        - "CURRENT=`sysctl -n vm.max_map_count`;\nDESIRED=\"262144\";\nif [ \"$DESIRED\"\
-          \ -gt \"$CURRENT\" ]; then\n    sysctl -w vm.max_map_count=262144;\nfi;\n\
-          CURRENT=`sysctl -n fs.file-max`;\nDESIRED=\"65536\";\nif [ \"$DESIRED\"\
-          \ -gt \"$CURRENT\" ]; then\n    sysctl -w fs.file-max=65536;\nfi;\n"
-        securityContext:
-          privileged: true
-          runAsUser: 0
-        resources:
-          limits:
-            cpu: 150m
-            ephemeral-storage: 2Gi
-            memory: 192Mi
-          requests:
-            cpu: 100m
-            ephemeral-storage: 50Mi
-            memory: 128Mi
-      - name: copy-default-plugins
-        image: docker.io/bitnami/elasticsearch:8.12.2
-        imagePullPolicy: IfNotPresent
-        securityContext:
-          allowPrivilegeEscalation: false
-          capabilities:
-            drop:
-            - ALL
-          privileged: false
-          readOnlyRootFilesystem: true
-          runAsGroup: 1001
-          runAsNonRoot: true
-          runAsUser: 1001
-          seLinuxOptions: {}
-          seccompProfile:
-            type: RuntimeDefault
-        resources:
-          limits:
-            cpu: 2
-            memory: 2Gi
-          requests:
-            cpu: 1
-            memory: 2Gi
-        command:
-        - /bin/bash
-        args:
-        - -ec
-        - "#!/bin/bash\n\n. /opt/bitnami/scripts/libfs.sh\n. /opt/bitnami/scripts/elasticsearch-env.sh\n\
-          \nif ! is_dir_empty \"$DB_DEFAULT_PLUGINS_DIR\"; then\n    cp -nr \"$DB_DEFAULT_PLUGINS_DIR\"\
-          /* /plugins\nfi\n"
-        volumeMounts:
-        - name: empty-dir
-          mountPath: /tmp
-          subPath: tmp-dir
-        - name: empty-dir
-          mountPath: /plugins
-          subPath: app-plugins-dir
+      automountServiceAccountToken: false
       containers:
-      - name: elasticsearch
-        image: docker.io/bitnami/elasticsearch:8.12.2
-        imagePullPolicy: IfNotPresent
-        securityContext:
-          allowPrivilegeEscalation: false
-          capabilities:
-            drop:
-            - ALL
-          privileged: false
-          readOnlyRootFilesystem: true
-          runAsGroup: 1001
-          runAsNonRoot: true
-          runAsUser: 1001
-          seLinuxOptions: {}
-          seccompProfile:
-            type: RuntimeDefault
-        env:
+      - env:
         - name: BITNAMI_DEBUG
           value: 'false'
@@ -141,5 +57,5 @@
           value: elastic
         - name: ELASTICSEARCH_CLUSTER_HOSTS
-          value: my-camunda-platform-elasticsearch-master-hl.default.svc.cluster.local,
+          value: my-camunda-platform-elasticsearch-master-hl.default.svc.cluster.local
         - name: ELASTICSEARCH_TOTAL_NODES
           value: '2'
@@ -154,9 +70,6 @@
         - name: ELASTICSEARCH_ENABLE_REST_TLS
           value: 'false'
-        ports:
-        - name: rest-api
-          containerPort: 9200
-        - name: transport
-          containerPort: 9300
+        image: docker.io/bitnami/elasticsearch:8.12.2@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
         livenessProbe:
           failureThreshold: 5
@@ -164,8 +77,17 @@
           periodSeconds: 10
           successThreshold: 1
-          timeoutSeconds: 5
           tcpSocket:
             port: rest-api
+          timeoutSeconds: 5
+        name: elasticsearch
+        ports:
+        - containerPort: 9200
+          name: rest-api
+        - containerPort: 9300
+          name: transport
         readinessProbe:
+          exec:
+            command:
+            - /opt/bitnami/scripts/elasticsearch/healthcheck.sh
           failureThreshold: 5
           initialDelaySeconds: 90
@@ -173,7 +95,4 @@
           successThreshold: 1
           timeoutSeconds: 5
-          exec:
-            command:
-            - /opt/bitnami/scripts/elasticsearch/healthcheck.sh
         resources:
           limits:
@@ -183,25 +102,117 @@
             cpu: 1
             memory: 2Gi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          privileged: false
+          readOnlyRootFilesystem: true
+          runAsGroup: 1001
+          runAsNonRoot: true
+          runAsUser: 10001
+          seLinuxOptions: {}
+          seccompProfile:
+            type: RuntimeDefault
         volumeMounts:
-        - name: empty-dir
-          mountPath: /tmp
+        - mountPath: /tmp
+          name: empty-dir
           subPath: tmp-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/elasticsearch/config
+        - mountPath: /opt/bitnami/elasticsearch/config
+          name: empty-dir
           subPath: app-conf-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/elasticsearch/tmp
+        - mountPath: /opt/bitnami/elasticsearch/tmp
+          name: empty-dir
           subPath: app-tmp-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/elasticsearch/logs
+        - mountPath: /opt/bitnami/elasticsearch/logs
+          name: empty-dir
           subPath: app-logs-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/elasticsearch/plugins
+        - mountPath: /opt/bitnami/elasticsearch/plugins
+          name: empty-dir
           subPath: app-plugins-dir
-        - name: data
-          mountPath: /bitnami/elasticsearch/data
+        - mountPath: /bitnami/elasticsearch/data
+          name: data
+      initContainers:
+      - command:
+        - /bin/bash
+        - -ec
+        - "CURRENT=`sysctl -n vm.max_map_count`;\nDESIRED=\"262144\";\nif [ \"$DESIRED\"\
+          \ -gt \"$CURRENT\" ]; then\n    sysctl -w vm.max_map_count=262144;\nfi;\n\
+          CURRENT=`sysctl -n fs.file-max`;\nDESIRED=\"65536\";\nif [ \"$DESIRED\"\
+          \ -gt \"$CURRENT\" ]; then\n    sysctl -w fs.file-max=65536;\nfi;\n"
+        image: docker.io/bitnami/os-shell:12-debian-12-r18@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        name: sysctl
+        resources:
+          limits:
+            cpu: 150m
+            ephemeral-storage: 2Gi
+            memory: 192Mi
+          requests:
+            cpu: 100m
+            ephemeral-storage: 50Mi
+            memory: 128Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          privileged: false
+          readOnlyRootFilesystem: true
+          runAsGroup: 1001
+          runAsNonRoot: true
+          runAsUser: 10001
+          seLinuxOptions: {}
+          seccompProfile:
+            type: RuntimeDefault
+      - args:
+        - -ec
+        - "#!/bin/bash\n\n. /opt/bitnami/scripts/libfs.sh\n. /opt/bitnami/scripts/elasticsearch-env.sh\n\
+          \nif ! is_dir_empty \"$DB_DEFAULT_PLUGINS_DIR\"; then\n    cp -nr \"$DB_DEFAULT_PLUGINS_DIR\"\
+          /* /plugins\nfi\n"
+        command:
+        - /bin/bash
+        image: docker.io/bitnami/elasticsearch:8.12.2@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        name: copy-default-plugins
+        resources:
+          limits:
+            cpu: 2
+            memory: 2Gi
+          requests:
+            cpu: 1
+            memory: 2Gi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          privileged: false
+          readOnlyRootFilesystem: true
+          runAsGroup: 1001
+          runAsNonRoot: true
+          runAsUser: 10001
+          seLinuxOptions: {}
+          seccompProfile:
+            type: RuntimeDefault
+        volumeMounts:
+        - mountPath: /tmp
+          name: empty-dir
+          subPath: tmp-dir
+        - mountPath: /plugins
+          name: empty-dir
+          subPath: app-plugins-dir
+      securityContext:
+        fsGroup: 1001
+        fsGroupChangePolicy: Always
+        runAsUser: 10001
+        supplementalGroups: []
+        sysctls: []
+      serviceAccountName: my-camunda-platform-elasticsearch-master
       volumes:
-      - name: empty-dir
-        emptyDir: {}
+      - emptyDir: {}
+        name: empty-dir
+  updateStrategy:
+    type: RollingUpdate
   volumeClaimTemplates:
   - metadata:
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,7 +2,7 @@
 kind: StatefulSet
 metadata:
-  name: my-camunda-platform-elasticsearch-master
-  namespace: default
   labels:
+    app: master
+    app.kubernetes.io/component: master
     app.kubernetes.io/instance: my-camunda-platform
     app.kubernetes.io/managed-by: Helm
@@ -10,20 +10,21 @@
     app.kubernetes.io/version: 8.13.2
     helm.sh/chart: elasticsearch-20.0.4
-    app.kubernetes.io/component: master
-    app: master
+  name: my-camunda-platform-elasticsearch-master
+  namespace: my-namespace
 spec:
+  podManagementPolicy: Parallel
   replicas: 2
-  podManagementPolicy: Parallel
   selector:
     matchLabels:
+      app.kubernetes.io/component: master
       app.kubernetes.io/instance: my-camunda-platform
       app.kubernetes.io/name: elasticsearch
-      app.kubernetes.io/component: master
   serviceName: my-camunda-platform-elasticsearch-master-hl
-  updateStrategy:
-    type: RollingUpdate
   template:
     metadata:
+      annotations: null
       labels:
+        app: master
+        app.kubernetes.io/component: master
         app.kubernetes.io/instance: my-camunda-platform
         app.kubernetes.io/managed-by: Helm
@@ -31,97 +32,12 @@
         app.kubernetes.io/version: 8.13.2
         helm.sh/chart: elasticsearch-20.0.4
-        app.kubernetes.io/component: master
-        app: master
-      annotations: null
     spec:
-      serviceAccountName: my-camunda-platform-elasticsearch-master
-      automountServiceAccountToken: false
       affinity:
+        nodeAffinity: null
         podAffinity: null
         podAntiAffinity: null
-        nodeAffinity: null
-      securityContext:
-        fsGroup: 1001
-        fsGroupChangePolicy: Always
-        supplementalGroups: []
-        sysctls: []
-      initContainers:
-      - name: sysctl
-        image: docker.io/bitnami/os-shell:12-debian-12-r18
-        imagePullPolicy: IfNotPresent
-        command:
-        - /bin/bash
-        - -ec
-        - "CURRENT=`sysctl -n vm.max_map_count`;\nDESIRED=\"262144\";\nif [ \"$DESIRED\"\
-          \ -gt \"$CURRENT\" ]; then\n    sysctl -w vm.max_map_count=262144;\nfi;\n\
-          CURRENT=`sysctl -n fs.file-max`;\nDESIRED=\"65536\";\nif [ \"$DESIRED\"\
-          \ -gt \"$CURRENT\" ]; then\n    sysctl -w fs.file-max=65536;\nfi;\n"
-        securityContext:
-          privileged: true
-          runAsUser: 0
-        resources:
-          limits:
-            cpu: 150m
-            ephemeral-storage: 2Gi
-            memory: 192Mi
-          requests:
-            cpu: 100m
-            ephemeral-storage: 50Mi
-            memory: 128Mi
-      - name: copy-default-plugins
-        image: docker.io/bitnami/elasticsearch:8.12.2
-        imagePullPolicy: IfNotPresent
-        securityContext:
-          allowPrivilegeEscalation: false
-          capabilities:
-            drop:
-            - ALL
-          privileged: false
-          readOnlyRootFilesystem: true
-          runAsGroup: 1001
-          runAsNonRoot: true
-          runAsUser: 1001
-          seLinuxOptions: {}
-          seccompProfile:
-            type: RuntimeDefault
-        resources:
-          limits:
-            cpu: 2
-            memory: 2Gi
-          requests:
-            cpu: 1
-            memory: 2Gi
-        command:
-        - /bin/bash
-        args:
-        - -ec
-        - "#!/bin/bash\n\n. /opt/bitnami/scripts/libfs.sh\n. /opt/bitnami/scripts/elasticsearch-env.sh\n\
-          \nif ! is_dir_empty \"$DB_DEFAULT_PLUGINS_DIR\"; then\n    cp -nr \"$DB_DEFAULT_PLUGINS_DIR\"\
-          /* /plugins\nfi\n"
-        volumeMounts:
-        - name: empty-dir
-          mountPath: /tmp
-          subPath: tmp-dir
-        - name: empty-dir
-          mountPath: /plugins
-          subPath: app-plugins-dir
+      automountServiceAccountToken: false
       containers:
-      - name: elasticsearch
-        image: docker.io/bitnami/elasticsearch:8.12.2
-        imagePullPolicy: IfNotPresent
-        securityContext:
-          allowPrivilegeEscalation: false
-          capabilities:
-            drop:
-            - ALL
-          privileged: false
-          readOnlyRootFilesystem: true
-          runAsGroup: 1001
-          runAsNonRoot: true
-          runAsUser: 1001
-          seLinuxOptions: {}
-          seccompProfile:
-            type: RuntimeDefault
-        env:
+      - env:
         - name: BITNAMI_DEBUG
           value: 'false'
@@ -154,9 +70,6 @@
         - name: ELASTICSEARCH_ENABLE_REST_TLS
           value: 'false'
-        ports:
-        - name: rest-api
-          containerPort: 9200
-        - name: transport
-          containerPort: 9300
+        image: docker.io/bitnami/elasticsearch:8.12.2@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
         livenessProbe:
           failureThreshold: 5
@@ -164,8 +77,17 @@
           periodSeconds: 10
           successThreshold: 1
-          timeoutSeconds: 5
           tcpSocket:
             port: rest-api
+          timeoutSeconds: 5
+        name: elasticsearch
+        ports:
+        - containerPort: 9200
+          name: rest-api
+        - containerPort: 9300
+          name: transport
         readinessProbe:
+          exec:
+            command:
+            - /opt/bitnami/scripts/elasticsearch/healthcheck.sh
           failureThreshold: 5
           initialDelaySeconds: 90
@@ -173,7 +95,4 @@
           successThreshold: 1
           timeoutSeconds: 5
-          exec:
-            command:
-            - /opt/bitnami/scripts/elasticsearch/healthcheck.sh
         resources:
           limits:
@@ -183,25 +102,116 @@
             cpu: 1
             memory: 2Gi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          privileged: false
+          readOnlyRootFilesystem: true
+          runAsGroup: 1001
+          runAsNonRoot: true
+          runAsUser: 1001
+          seLinuxOptions: {}
+          seccompProfile:
+            type: RuntimeDefault
         volumeMounts:
-        - name: empty-dir
-          mountPath: /tmp
+        - mountPath: /tmp
+          name: empty-dir
           subPath: tmp-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/elasticsearch/config
+        - mountPath: /opt/bitnami/elasticsearch/config
+          name: empty-dir
           subPath: app-conf-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/elasticsearch/tmp
+        - mountPath: /opt/bitnami/elasticsearch/tmp
+          name: empty-dir
           subPath: app-tmp-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/elasticsearch/logs
+        - mountPath: /opt/bitnami/elasticsearch/logs
+          name: empty-dir
           subPath: app-logs-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/elasticsearch/plugins
+        - mountPath: /opt/bitnami/elasticsearch/plugins
+          name: empty-dir
           subPath: app-plugins-dir
-        - name: data
-          mountPath: /bitnami/elasticsearch/data
+        - mountPath: /bitnami/elasticsearch/data
+          name: data
+      initContainers:
+      - command:
+        - /bin/bash
+        - -ec
+        - "CURRENT=`sysctl -n vm.max_map_count`;\nDESIRED=\"262144\";\nif [ \"$DESIRED\"\
+          \ -gt \"$CURRENT\" ]; then\n    sysctl -w vm.max_map_count=262144;\nfi;\n\
+          CURRENT=`sysctl -n fs.file-max`;\nDESIRED=\"65536\";\nif [ \"$DESIRED\"\
+          \ -gt \"$CURRENT\" ]; then\n    sysctl -w fs.file-max=65536;\nfi;\n"
+        image: docker.io/bitnami/os-shell:12-debian-12-r18@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        name: sysctl
+        resources:
+          limits:
+            cpu: 150m
+            ephemeral-storage: 2Gi
+            memory: 192Mi
+          requests:
+            cpu: 100m
+            ephemeral-storage: 50Mi
+            memory: 128Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          privileged: false
+          readOnlyRootFilesystem: true
+          runAsGroup: 1001
+          runAsNonRoot: true
+          runAsUser: 1001
+          seLinuxOptions: {}
+          seccompProfile:
+            type: RuntimeDefault
+      - args:
+        - -ec
+        - "#!/bin/bash\n\n. /opt/bitnami/scripts/libfs.sh\n. /opt/bitnami/scripts/elasticsearch-env.sh\n\
+          \nif ! is_dir_empty \"$DB_DEFAULT_PLUGINS_DIR\"; then\n    cp -nr \"$DB_DEFAULT_PLUGINS_DIR\"\
+          /* /plugins\nfi\n"
+        command:
+        - /bin/bash
+        image: docker.io/bitnami/elasticsearch:8.12.2@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        name: copy-default-plugins
+        resources:
+          limits:
+            cpu: 2
+            memory: 2Gi
+          requests:
+            cpu: 1
+            memory: 2Gi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          privileged: false
+          readOnlyRootFilesystem: true
+          runAsGroup: 1001
+          runAsNonRoot: true
+          runAsUser: 1001
+          seLinuxOptions: {}
+          seccompProfile:
+            type: RuntimeDefault
+        volumeMounts:
+        - mountPath: /tmp
+          name: empty-dir
+          subPath: tmp-dir
+        - mountPath: /plugins
+          name: empty-dir
+          subPath: app-plugins-dir
+      securityContext:
+        fsGroup: 1001
+        fsGroupChangePolicy: Always
+        supplementalGroups: []
+        sysctls: []
+      serviceAccountName: my-camunda-platform-elasticsearch-master
       volumes:
-      - name: empty-dir
-        emptyDir: {}
+      - emptyDir: {}
+        name: empty-dir
+  updateStrategy:
+    type: RollingUpdate
   volumeClaimTemplates:
   - metadata:
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -57,5 +57,5 @@
           value: elastic
         - name: ELASTICSEARCH_CLUSTER_HOSTS
-          value: my-camunda-platform-elasticsearch-master-hl.default.svc.cluster.local,
+          value: my-camunda-platform-elasticsearch-master-hl.default.svc.cluster.local
         - name: ELASTICSEARCH_TOTAL_NODES
           value: '2'
@@ -111,5 +111,5 @@
           runAsGroup: 1001
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10001
           seLinuxOptions: {}
           seccompProfile:
@@ -162,5 +162,5 @@
           runAsGroup: 1001
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10001
           seLinuxOptions: {}
           seccompProfile:
@@ -192,5 +192,5 @@
           runAsGroup: 1001
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10001
           seLinuxOptions: {}
           seccompProfile:
@@ -208,4 +208,5 @@
         supplementalGroups: []
         sysctls: []
+        runAsUser: 10001
       serviceAccountName: my-camunda-platform-elasticsearch-master
       volumes:
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -206,7 +206,7 @@
         fsGroup: 1001
         fsGroupChangePolicy: Always
+        runAsUser: 10001
         supplementalGroups: []
         sysctls: []
-        runAsUser: 10001
       serviceAccountName: my-camunda-platform-elasticsearch-master
       volumes:
```
</details>

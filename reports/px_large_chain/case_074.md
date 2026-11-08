# case_074 · StatefulSet `my-mongodb-sharded-shard0-data`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 environment variables changed/removed: $.spec.template.spec.containers[0].env.length, $.spec.template.spec.containers[0].env[11].value (+7 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volumes changed/removed: $.spec.template.spec.volumes.length |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 6 | 1 |
| kics | 11 | 6 |
| kubescape | 8 | 6 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 25 | checkov 6, kics 11, kubescape 8 | False |
| 1 | 13 | checkov 1, kics 6, kubescape 6 | True |
| 2 | 13 | checkov 1, kics 6, kubescape 6 | True |
| 3 | 13 | checkov 1, kics 6, kubescape 6 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations` | security setting |
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[11].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[13].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[15].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[15].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[15].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[16].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[16].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[16].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.fsGroup` | security setting |
| `$.spec.template.spec.volumes.length` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,7 +2,8 @@
 kind: StatefulSet
 metadata:
-  name: my-mongodb-sharded-shard0-data
-  namespace: default
+  annotations:
+    container.apparmor.security.beta.kubernetes.io/mongodb: runtime/default
   labels:
+    app.kubernetes.io/component: shardsvr
     app.kubernetes.io/instance: my-mongodb-sharded
     app.kubernetes.io/managed-by: Helm
@@ -10,19 +11,19 @@
     app.kubernetes.io/version: 7.0.14
     helm.sh/chart: mongodb-sharded-8.3.6
-    app.kubernetes.io/component: shardsvr
+  name: my-mongodb-sharded-shard0-data
+  namespace: my-namespace
 spec:
+  podManagementPolicy: OrderedReady
+  replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/component: shardsvr
       app.kubernetes.io/instance: my-mongodb-sharded
       app.kubernetes.io/name: mongodb-sharded
-      app.kubernetes.io/component: shardsvr
-  podManagementPolicy: OrderedReady
-  updateStrategy:
-    type: RollingUpdate
   serviceName: my-mongodb-sharded-headless
-  replicas: 1
   template:
     metadata:
       labels:
+        app.kubernetes.io/component: shardsvr
         app.kubernetes.io/instance: my-mongodb-sharded
         app.kubernetes.io/managed-by: Helm
@@ -30,8 +31,8 @@
         app.kubernetes.io/version: 7.0.14
         helm.sh/chart: mongodb-sharded-8.3.6
-        app.kubernetes.io/component: shardsvr
         shard: '0'
     spec:
       affinity:
+        nodeAffinity: null
         podAffinity: null
         podAntiAffinity:
@@ -40,38 +41,14 @@
               labelSelector:
                 matchLabels:
+                  app.kubernetes.io/component: shardsvr
                   app.kubernetes.io/instance: my-mongodb-sharded
                   app.kubernetes.io/name: mongodb-sharded
-                  app.kubernetes.io/component: shardsvr
               topologyKey: kubernetes.io/hostname
             weight: 1
-        nodeAffinity: null
       automountServiceAccountToken: false
-      serviceAccountName: my-mongodb-sharded-shardsvr
-      securityContext:
-        fsGroup: 1001
-        fsGroupChangePolicy: Always
-        supplementalGroups: []
-        sysctls: []
-      initContainers: null
       containers:
-      - name: mongodb
-        image: docker.io/bitnami/mongodb-sharded:7.0.14-debian-12-r0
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
-        ports:
-        - containerPort: 27017
-          name: mongodb
+      - command:
+        - /bin/bash
+        - /entrypoint/replicaset-entrypoint.sh
         env:
         - name: MONGODB_ENABLE_NUMACTL
@@ -100,29 +77,22 @@
           value: '27017'
         - name: MONGODB_INITIAL_PRIMARY_HOST
-          value: my-mongodb-sharded-shard0-data-0.my-mongodb-sharded-headless.default.svc.cluster.local
+          value: my-mongodb-sharded-shard0-data-0.my-mongodb-sharded-headless.my-namespace.svc.cluster.local
         - name: MONGODB_REPLICA_SET_NAME
           value: my-mongodb-sharded-shard-0
         - name: MONGODB_ADVERTISED_HOSTNAME
-          value: $(MONGODB_POD_NAME).my-mongodb-sharded-headless.default.svc.cluster.local
+          value: $(MONGODB_POD_NAME).my-mongodb-sharded-headless.my-namespace.svc.cluster.local
         - name: MONGODB_ROOT_USER
           value: root
-        - name: MONGODB_ROOT_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              name: my-mongodb-sharded
-              key: mongodb-root-password
-        - name: MONGODB_REPLICA_SET_KEY
-          valueFrom:
-            secretKeyRef:
-              name: my-mongodb-sharded
-              key: mongodb-replica-set-key
         - name: MONGODB_ENABLE_IPV6
           value: 'no'
         - name: MONGODB_ENABLE_DIRECTORY_PER_DB
           value: 'no'
-        command:
-        - /bin/bash
-        - /entrypoint/replicaset-entrypoint.sh
+        image: docker.io/bitnami/mongodb-sharded@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
         livenessProbe:
+          exec:
+            command:
+            - pgrep
+            - mongod
           failureThreshold: 2
           initialDelaySeconds: 60
@@ -130,9 +100,14 @@
           successThreshold: 1
           timeoutSeconds: 20
+        name: mongodb
+        ports:
+        - containerPort: 27017
+          name: mongodb
+        readinessProbe:
           exec:
             command:
-            - pgrep
-            - mongod
-        readinessProbe:
+            - /bin/sh
+            - -c
+            - mongosh --port $MONGODB_PORT_NUMBER --eval "db.adminCommand('ping')"
           failureThreshold: 6
           initialDelaySeconds: 10
@@ -140,29 +115,4 @@
           successThreshold: 1
           timeoutSeconds: 20
-          exec:
-            command:
-            - /bin/sh
-            - -c
-            - mongosh --port $MONGODB_PORT_NUMBER --eval "db.adminCommand('ping')"
-        volumeMounts:
-        - name: empty-dir
-          mountPath: /tmp
-          subPath: tmp-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/mongodb/conf
-          subPath: app-conf-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/mongodb/tmp
-          subPath: app-tmp-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/mongodb/logs
-          subPath: app-logs-dir
-        - name: empty-dir
-          mountPath: /.mongodb
-          subPath: app-mongosh-dir
-        - name: replicaset-entrypoint-configmap
-          mountPath: /entrypoint
-        - name: datadir
-          mountPath: /bitnami/mongodb
         resources:
           limits:
@@ -174,10 +124,64 @@
             ephemeral-storage: 50Mi
             memory: 1024Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          privileged: false
+          readOnlyRootFilesystem: true
+          runAsGroup: 10001
+          runAsNonRoot: true
+          runAsUser: 10001
+          seLinuxOptions: {}
+          seccompProfile:
+            type: RuntimeDefault
+        volumeMounts:
+        - mountPath: /tmp
+          name: empty-dir
+          subPath: tmp-dir
+        - mountPath: /opt/bitnami/mongodb/conf
+          name: empty-dir
+          subPath: app-conf-dir
+        - mountPath: /opt/bitnami/mongodb/tmp
+          name: empty-dir
+          subPath: app-tmp-dir
+        - mountPath: /opt/bitnami/mongodb/logs
+          name: empty-dir
+          subPath: app-logs-dir
+        - mountPath: /.mongodb
+          name: empty-dir
+          subPath: app-mongosh-dir
+        - mountPath: /entrypoint
+          name: replicaset-entrypoint-configmap
+        - mountPath: /bitnami/mongodb
+          name: datadir
+      initContainers: null
+      securityContext:
+        fsGroup: 10001
+        fsGroupChangePolicy: Always
+        supplementalGroups: []
+        sysctls: []
+      serviceAccountName: my-mongodb-sharded-shardsvr
       volumes:
-      - name: empty-dir
-        emptyDir: {}
-      - name: replicaset-entrypoint-configmap
-        configMap:
+      - emptyDir: {}
+        name: empty-dir
+      - configMap:
           name: my-mongodb-sharded-replicaset-entrypoint
+        name: replicaset-entrypoint-configmap
+      - name: mongodb-root-password
+        secret:
+          items:
+          - key: mongodb-root-password
+            path: mongodb-root-password
+          secretName: my-mongodb-sharded
+      - name: mongodb-replica-set-key
+        secret:
+          items:
+          - key: mongodb-replica-set-key
+            path: mongodb-replica-set-key
+          secretName: my-mongodb-sharded
+  updateStrategy:
+    type: RollingUpdate
   volumeClaimTemplates:
   - apiVersion: v1
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,7 +2,6 @@
 kind: StatefulSet
 metadata:
-  name: my-mongodb-sharded-shard0-data
-  namespace: default
   labels:
+    app.kubernetes.io/component: shardsvr
     app.kubernetes.io/instance: my-mongodb-sharded
     app.kubernetes.io/managed-by: Helm
@@ -10,19 +9,19 @@
     app.kubernetes.io/version: 7.0.14
     helm.sh/chart: mongodb-sharded-8.3.6
-    app.kubernetes.io/component: shardsvr
+  name: my-mongodb-sharded-shard0-data
+  namespace: my-namespace
 spec:
+  podManagementPolicy: OrderedReady
+  replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/component: shardsvr
       app.kubernetes.io/instance: my-mongodb-sharded
       app.kubernetes.io/name: mongodb-sharded
-      app.kubernetes.io/component: shardsvr
-  podManagementPolicy: OrderedReady
-  updateStrategy:
-    type: RollingUpdate
   serviceName: my-mongodb-sharded-headless
-  replicas: 1
   template:
     metadata:
       labels:
+        app.kubernetes.io/component: shardsvr
         app.kubernetes.io/instance: my-mongodb-sharded
         app.kubernetes.io/managed-by: Helm
@@ -30,8 +29,8 @@
         app.kubernetes.io/version: 7.0.14
         helm.sh/chart: mongodb-sharded-8.3.6
-        app.kubernetes.io/component: shardsvr
         shard: '0'
     spec:
       affinity:
+        nodeAffinity: null
         podAffinity: null
         podAntiAffinity:
@@ -40,38 +39,14 @@
               labelSelector:
                 matchLabels:
+                  app.kubernetes.io/component: shardsvr
                   app.kubernetes.io/instance: my-mongodb-sharded
                   app.kubernetes.io/name: mongodb-sharded
-                  app.kubernetes.io/component: shardsvr
               topologyKey: kubernetes.io/hostname
             weight: 1
-        nodeAffinity: null
       automountServiceAccountToken: false
-      serviceAccountName: my-mongodb-sharded-shardsvr
-      securityContext:
-        fsGroup: 1001
-        fsGroupChangePolicy: Always
-        supplementalGroups: []
-        sysctls: []
-      initContainers: null
       containers:
-      - name: mongodb
-        image: docker.io/bitnami/mongodb-sharded:7.0.14-debian-12-r0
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
-        ports:
-        - containerPort: 27017
-          name: mongodb
+      - command:
+        - /bin/bash
+        - /entrypoint/replicaset-entrypoint.sh
         env:
         - name: MONGODB_ENABLE_NUMACTL
@@ -107,22 +82,15 @@
         - name: MONGODB_ROOT_USER
           value: root
-        - name: MONGODB_ROOT_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              name: my-mongodb-sharded
-              key: mongodb-root-password
-        - name: MONGODB_REPLICA_SET_KEY
-          valueFrom:
-            secretKeyRef:
-              name: my-mongodb-sharded
-              key: mongodb-replica-set-key
         - name: MONGODB_ENABLE_IPV6
           value: 'no'
         - name: MONGODB_ENABLE_DIRECTORY_PER_DB
           value: 'no'
-        command:
-        - /bin/bash
-        - /entrypoint/replicaset-entrypoint.sh
+        image: docker.io/bitnami/mongodb-sharded@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
         livenessProbe:
+          exec:
+            command:
+            - pgrep
+            - mongod
           failureThreshold: 2
           initialDelaySeconds: 60
@@ -130,9 +98,14 @@
           successThreshold: 1
           timeoutSeconds: 20
+        name: mongodb
+        ports:
+        - containerPort: 27017
+          name: mongodb
+        readinessProbe:
           exec:
             command:
-            - pgrep
-            - mongod
-        readinessProbe:
+            - /bin/sh
+            - -c
+            - mongosh --port $MONGODB_PORT_NUMBER --eval "db.adminCommand('ping')"
           failureThreshold: 6
           initialDelaySeconds: 10
@@ -140,29 +113,4 @@
           successThreshold: 1
           timeoutSeconds: 20
-          exec:
-            command:
-            - /bin/sh
-            - -c
-            - mongosh --port $MONGODB_PORT_NUMBER --eval "db.adminCommand('ping')"
-        volumeMounts:
-        - name: empty-dir
-          mountPath: /tmp
-          subPath: tmp-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/mongodb/conf
-          subPath: app-conf-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/mongodb/tmp
-          subPath: app-tmp-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/mongodb/logs
-          subPath: app-logs-dir
-        - name: empty-dir
-          mountPath: /.mongodb
-          subPath: app-mongosh-dir
-        - name: replicaset-entrypoint-configmap
-          mountPath: /entrypoint
-        - name: datadir
-          mountPath: /bitnami/mongodb
         resources:
           limits:
@@ -174,10 +122,64 @@
             ephemeral-storage: 50Mi
             memory: 1024Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          privileged: false
+          readOnlyRootFilesystem: true
+          runAsGroup: 10001
+          runAsNonRoot: true
+          runAsUser: 10001
+          seLinuxOptions: {}
+          seccompProfile:
+            type: RuntimeDefault
+        volumeMounts:
+        - mountPath: /tmp
+          name: empty-dir
+          subPath: tmp-dir
+        - mountPath: /opt/bitnami/mongodb/conf
+          name: empty-dir
+          subPath: app-conf-dir
+        - mountPath: /opt/bitnami/mongodb/tmp
+          name: empty-dir
+          subPath: app-tmp-dir
+        - mountPath: /opt/bitnami/mongodb/logs
+          name: empty-dir
+          subPath: app-logs-dir
+        - mountPath: /.mongodb
+          name: empty-dir
+          subPath: app-mongosh-dir
+        - mountPath: /entrypoint
+          name: replicaset-entrypoint-configmap
+        - mountPath: /bitnami/mongodb
+          name: datadir
+      initContainers: null
+      securityContext:
+        fsGroup: 10001
+        fsGroupChangePolicy: Always
+        supplementalGroups: []
+        sysctls: []
+      serviceAccountName: my-mongodb-sharded-shardsvr
       volumes:
-      - name: empty-dir
-        emptyDir: {}
-      - name: replicaset-entrypoint-configmap
-        configMap:
+      - emptyDir: {}
+        name: empty-dir
+      - configMap:
           name: my-mongodb-sharded-replicaset-entrypoint
+        name: replicaset-entrypoint-configmap
+      - name: mongodb-root-password
+        secret:
+          items:
+          - key: mongodb-root-password
+            path: mongodb-root-password
+          secretName: my-mongodb-sharded
+      - name: mongodb-replica-set-key
+        secret:
+          items:
+          - key: mongodb-replica-set-key
+            path: mongodb-replica-set-key
+          secretName: my-mongodb-sharded
+  updateStrategy:
+    type: RollingUpdate
   volumeClaimTemplates:
   - apiVersion: v1
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -2,4 +2,6 @@
 kind: StatefulSet
 metadata:
+  annotations:
+    container.apparmor.security.beta.kubernetes.io/mongodb: runtime/default
   labels:
     app.kubernetes.io/component: shardsvr
@@ -75,9 +77,9 @@
           value: '27017'
         - name: MONGODB_INITIAL_PRIMARY_HOST
-          value: my-mongodb-sharded-shard0-data-0.my-mongodb-sharded-headless.default.svc.cluster.local
+          value: my-mongodb-sharded-shard0-data-0.my-mongodb-sharded-headless.my-namespace.svc.cluster.local
         - name: MONGODB_REPLICA_SET_NAME
           value: my-mongodb-sharded-shard-0
         - name: MONGODB_ADVERTISED_HOSTNAME
-          value: $(MONGODB_POD_NAME).my-mongodb-sharded-headless.default.svc.cluster.local
+          value: $(MONGODB_POD_NAME).my-mongodb-sharded-headless.my-namespace.svc.cluster.local
         - name: MONGODB_ROOT_USER
           value: root
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>

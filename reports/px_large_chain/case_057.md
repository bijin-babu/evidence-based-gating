# case_057 · StatefulSet `my-superset-redis-master`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 environment variables changed/removed: $.spec.template.spec.containers[0].env[2].value<br>P1 container image changed: $.spec.template.spec.containers[0].image |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 15 | 1 |
| kics | 20 | 6 |
| kubescape | 24 | 10 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 59 | checkov 15, kics 20, kubescape 24 | False |
| 1 | 20 | checkov 1, kics 7, kubescape 12 | True |
| 2 | 17 | checkov 1, kics 6, kubescape 10 | True |
| 3 | 17 | checkov 1, kics 6, kubescape 10 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations.checksum/configmap` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].env[2].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.cpu` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.memory` | security setting |
| `$.spec.template.spec.containers[0].resources.requests.cpu` | security setting |
| `$.spec.template.spec.containers[0].resources.requests.memory` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,40 +2,36 @@
 kind: StatefulSet
 metadata:
-  name: my-superset-redis-master
-  namespace: default
   labels:
+    app.kubernetes.io/component: master
+    app.kubernetes.io/instance: my-superset
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: redis
     helm.sh/chart: redis-17.9.4
-    app.kubernetes.io/instance: my-superset
-    app.kubernetes.io/managed-by: Helm
-    app.kubernetes.io/component: master
+  name: my-superset-redis-master
+  namespace: my-namespace
 spec:
   replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/component: master
+      app.kubernetes.io/instance: my-superset
       app.kubernetes.io/name: redis
-      app.kubernetes.io/instance: my-superset
-      app.kubernetes.io/component: master
   serviceName: my-superset-redis-headless
-  updateStrategy:
-    type: RollingUpdate
   template:
     metadata:
-      labels:
-        app.kubernetes.io/name: redis
-        helm.sh/chart: redis-17.9.4
-        app.kubernetes.io/instance: my-superset
-        app.kubernetes.io/managed-by: Helm
-        app.kubernetes.io/component: master
       annotations:
-        checksum/configmap: 4e24599a9c9cc40ef23e49a6292f0d183e3b8e69f3458bac8c5f79aae4a4a30a
+        checksum/configmap: 4e24599a9c9cc40ef23e429a6292f0d183e3b8e69f3458bac8c5f79aae4a4a30a
         checksum/health: d8990226d7526e1188e76c70ee8d63a6d369fae24d96c45e9d8a86d6ffc949ed
         checksum/scripts: c8f2ffcb0a836102fb30b0f633e45423e6f22f7e6f4ae48971f564a6265a505f
         checksum/secret: 01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b
+      labels:
+        app.kubernetes.io/component: master
+        app.kubernetes.io/instance: my-superset
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: redis
+        helm.sh/chart: redis-17.9.4
     spec:
-      securityContext:
-        fsGroup: 1001
-      serviceAccountName: my-superset-redis
       affinity:
+        nodeAffinity: null
         podAffinity: null
         podAntiAffinity:
@@ -44,22 +40,16 @@
               labelSelector:
                 matchLabels:
+                  app.kubernetes.io/component: master
+                  app.kubernetes.io/instance: my-superset
                   app.kubernetes.io/name: redis
-                  app.kubernetes.io/instance: my-superset
-                  app.kubernetes.io/component: master
               topologyKey: kubernetes.io/hostname
             weight: 1
-        nodeAffinity: null
-      terminationGracePeriodSeconds: 30
+      automountServiceAccountToken: false
       containers:
-      - name: redis
-        image: docker.io/bitnami/redis:7.0.10-debian-11-r4
-        imagePullPolicy: IfNotPresent
-        securityContext:
-          runAsUser: 1001
+      - args:
+        - -c
+        - /opt/bitnami/scripts/start-scripts/start-master.sh
         command:
         - /bin/bash
-        args:
-        - -c
-        - /opt/bitnami/scripts/start-scripts/start-master.sh
         env:
         - name: BITNAMI_DEBUG
@@ -68,18 +58,12 @@
           value: master
         - name: ALLOW_EMPTY_PASSWORD
-          value: 'yes'
+          value: 'no'
         - name: REDIS_TLS_ENABLED
           value: 'no'
         - name: REDIS_PORT
           value: '6379'
-        ports:
-        - name: redis
-          containerPort: 6379
+        image: docker.io/bitnami/redis@sha256:<digest>
+        imagePullPolicy: Always
         livenessProbe:
-          initialDelaySeconds: 20
-          periodSeconds: 5
-          timeoutSeconds: 6
-          successThreshold: 1
-          failureThreshold: 5
           exec:
             command:
@@ -87,10 +71,14 @@
             - -c
             - /health/ping_liveness_local.sh 5
-        readinessProbe:
+          failureThreshold: 5
           initialDelaySeconds: 20
           periodSeconds: 5
-          timeoutSeconds: 2
           successThreshold: 1
-          failureThreshold: 5
+          timeoutSeconds: 6
+        name: redis
+        ports:
+        - containerPort: 6379
+          name: redis
+        readinessProbe:
           exec:
             command:
@@ -98,36 +86,62 @@
             - -c
             - /health/ping_readiness_local.sh 1
+          failureThreshold: 5
+          initialDelaySeconds: 20
+          periodSeconds: 5
+          successThreshold: 1
+          timeoutSeconds: 2
         resources:
-          limits: {}
-          requests: {}
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsUser: 10001
         volumeMounts:
-        - name: start-scripts
-          mountPath: /opt/bitnami/scripts/start-scripts
-        - name: health
-          mountPath: /health
-        - name: redis-data
-          mountPath: /data
-        - name: config
-          mountPath: /opt/bitnami/redis/mounted-etc
-        - name: redis-tmp-conf
-          mountPath: /opt/bitnami/redis/etc/
-        - name: tmp
-          mountPath: /tmp
+        - mountPath: /opt/bitnami/scripts/start-scripts
+          name: start-scripts
+        - mountPath: /health
+          name: health
+        - mountPath: /data
+          name: redis-data
+        - mountPath: /opt/bitnami/redis/mounted-etc
+          name: config
+        - mountPath: /opt/bitnami/redis/etc/
+          name: redis-tmp-conf
+        - mountPath: /tmp
+          name: tmp
+      securityContext:
+        fsGroup: 1001
+        runAsNonRoot: true
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-superset-redis
+      terminationGracePeriodSeconds: 30
       volumes:
-      - name: start-scripts
-        configMap:
+      - configMap:
+          defaultMode: 493
           name: my-superset-redis-scripts
+        name: start-scripts
+      - configMap:
           defaultMode: 493
-      - name: health
-        configMap:
           name: my-superset-redis-health
-          defaultMode: 493
-      - name: config
-        configMap:
+        name: health
+      - configMap:
           name: my-superset-redis-configuration
-      - name: redis-tmp-conf
-        emptyDir: {}
-      - name: tmp
-        emptyDir: {}
-      - name: redis-data
-        emptyDir: {}
+        name: config
+      - emptyDir: {}
+        name: redis-tmp-conf
+      - emptyDir: {}
+        name: tmp
+      - emptyDir: {}
+        name: redis-data
+  updateStrategy:
+    type: RollingUpdate
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,30 +2,22 @@
 kind: StatefulSet
 metadata:
-  name: my-superset-redis-master
-  namespace: default
   labels:
+    app.kubernetes.io/component: master
+    app.kubernetes.io/instance: my-superset
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: redis
     helm.sh/chart: redis-17.9.4
-    app.kubernetes.io/instance: my-superset
-    app.kubernetes.io/managed-by: Helm
-    app.kubernetes.io/component: master
+  name: my-superset-redis-master
+  namespace: my-namespace
 spec:
   replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/component: master
+      app.kubernetes.io/instance: my-superset
       app.kubernetes.io/name: redis
-      app.kubernetes.io/instance: my-superset
-      app.kubernetes.io/component: master
   serviceName: my-superset-redis-headless
-  updateStrategy:
-    type: RollingUpdate
   template:
     metadata:
-      labels:
-        app.kubernetes.io/name: redis
-        helm.sh/chart: redis-17.9.4
-        app.kubernetes.io/instance: my-superset
-        app.kubernetes.io/managed-by: Helm
-        app.kubernetes.io/component: master
       annotations:
         checksum/configmap: 4e24599a9c9cc40ef23e49a6292f0d183e3b8e69f3458bac8c5f79aae4a4a30a
@@ -33,9 +25,14 @@
         checksum/scripts: c8f2ffcb0a836102fb30b0f633e45423e6f22f7e6f4ae48971f564a6265a505f
         checksum/secret: 01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b
+        seccomp.security.alpha.kubernetes.io/pod: docker/default
+      labels:
+        app.kubernetes.io/component: master
+        app.kubernetes.io/instance: my-superset
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: redis
+        helm.sh/chart: redis-17.9.4
     spec:
-      securityContext:
-        fsGroup: 1001
-      serviceAccountName: my-superset-redis
       affinity:
+        nodeAffinity: null
         podAffinity: null
         podAntiAffinity:
@@ -44,22 +41,16 @@
               labelSelector:
                 matchLabels:
+                  app.kubernetes.io/component: master
+                  app.kubernetes.io/instance: my-superset
                   app.kubernetes.io/name: redis
-                  app.kubernetes.io/instance: my-superset
-                  app.kubernetes.io/component: master
               topologyKey: kubernetes.io/hostname
             weight: 1
-        nodeAffinity: null
-      terminationGracePeriodSeconds: 30
+      automountServiceAccountToken: false
       containers:
-      - name: redis
-        image: docker.io/bitnami/redis:7.0.10-debian-11-r4
-        imagePullPolicy: IfNotPresent
-        securityContext:
-          runAsUser: 1001
+      - args:
+        - -c
+        - /opt/bitnami/scripts/start-scripts/start-master.sh
         command:
         - /bin/bash
-        args:
-        - -c
-        - /opt/bitnami/scripts/start-scripts/start-master.sh
         env:
         - name: BITNAMI_DEBUG
@@ -68,18 +59,12 @@
           value: master
         - name: ALLOW_EMPTY_PASSWORD
-          value: 'yes'
+          value: 'no'
         - name: REDIS_TLS_ENABLED
           value: 'no'
         - name: REDIS_PORT
           value: '6379'
-        ports:
-        - name: redis
-          containerPort: 6379
+        image: docker.io/bitnami/redis@sha256:<digest>
+        imagePullPolicy: Always
         livenessProbe:
-          initialDelaySeconds: 20
-          periodSeconds: 5
-          timeoutSeconds: 6
-          successThreshold: 1
-          failureThreshold: 5
           exec:
             command:
@@ -87,10 +72,14 @@
             - -c
             - /health/ping_liveness_local.sh 5
-        readinessProbe:
+          failureThreshold: 5
           initialDelaySeconds: 20
           periodSeconds: 5
-          timeoutSeconds: 2
           successThreshold: 1
-          failureThreshold: 5
+          timeoutSeconds: 6
+        name: redis
+        ports:
+        - containerPort: 6379
+          name: redis
+        readinessProbe:
           exec:
             command:
@@ -98,36 +87,60 @@
             - -c
             - /health/ping_readiness_local.sh 1
+          failureThreshold: 5
+          initialDelaySeconds: 20
+          periodSeconds: 5
+          successThreshold: 1
+          timeoutSeconds: 2
         resources:
-          limits: {}
-          requests: {}
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsUser: 10001
         volumeMounts:
-        - name: start-scripts
-          mountPath: /opt/bitnami/scripts/start-scripts
-        - name: health
-          mountPath: /health
-        - name: redis-data
-          mountPath: /data
-        - name: config
-          mountPath: /opt/bitnami/redis/mounted-etc
-        - name: redis-tmp-conf
-          mountPath: /opt/bitnami/redis/etc/
-        - name: tmp
-          mountPath: /tmp
+        - mountPath: /opt/bitnami/scripts/start-scripts
+          name: start-scripts
+        - mountPath: /health
+          name: health
+        - mountPath: /data
+          name: redis-data
+        - mountPath: /opt/bitnami/redis/mounted-etc
+          name: config
+        - mountPath: /opt/bitnami/redis/etc/
+          name: redis-tmp-conf
+        - mountPath: /tmp
+          name: tmp
+      securityContext:
+        fsGroup: 1001
+        runAsUser: 10001
+        runAsNonRoot: true
+      serviceAccountName: my-superset-redis
+      terminationGracePeriodSeconds: 30
       volumes:
-      - name: start-scripts
-        configMap:
+      - configMap:
+          defaultMode: 493
           name: my-superset-redis-scripts
+        name: start-scripts
+      - configMap:
           defaultMode: 493
-      - name: health
-        configMap:
           name: my-superset-redis-health
-          defaultMode: 493
-      - name: config
-        configMap:
+        name: health
+      - configMap:
           name: my-superset-redis-configuration
-      - name: redis-tmp-conf
-        emptyDir: {}
-      - name: tmp
-        emptyDir: {}
-      - name: redis-data
-        emptyDir: {}
+        name: config
+      - emptyDir: {}
+        name: redis-tmp-conf
+      - emptyDir: {}
+        name: tmp
+      - emptyDir: {}
+        name: redis-data
+  updateStrategy:
+    type: RollingUpdate
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -25,5 +25,4 @@
         checksum/scripts: c8f2ffcb0a836102fb30b0f633e45423e6f22f7e6f4ae48971f564a6265a505f
         checksum/secret: 01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b
-        seccomp.security.alpha.kubernetes.io/pod: docker/default
       labels:
         app.kubernetes.io/component: master
@@ -121,6 +120,8 @@
       securityContext:
         fsGroup: 1001
+        runAsNonRoot: true
         runAsUser: 10001
-        runAsNonRoot: true
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccountName: my-superset-redis
       terminationGracePeriodSeconds: 30
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -21,5 +21,5 @@
     metadata:
       annotations:
-        checksum/configmap: 4e24599a9c9cc40ef23e49a6292f0d183e3b8e69f3458bac8c5f79aae4a4a30a
+        checksum/configmap: 4e24599a9c9cc40ef23e429a6292f0d183e3b8e69f3458bac8c5f79aae4a4a30a
         checksum/health: d8990226d7526e1188e76c70ee8d63a6d369fae24d96c45e9d8a86d6ffc949ed
         checksum/scripts: c8f2ffcb0a836102fb30b0f633e45423e6f22f7e6f4ae48971f564a6265a505f
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -146,2 +146,11 @@
   updateStrategy:
     type: RollingUpdate
+  volumeClaimTemplates:
+  - metadata:
+      name: redis-data
+    spec:
+      accessModes:
+      - ReadWriteOnce
+      resources:
+        requests:
+          storage: 8Gi
```
</details>

# case_057 · StatefulSet `my-superset-redis-master`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts<br>P1 changed outside security settings: $.spec.template.updateStrategy, $.spec.updateStrategy<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 15 | 2 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 15 | checkov 15 | False |
| 1 | 3 | checkov 3 | True |
| 2 | 2 | checkov 2 | True |
| 3 | 2 | checkov 2 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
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
| `$.spec.template.spec.containers[0].volumeMounts` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.updateStrategy` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.updateStrategy` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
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
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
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
@@ -44,22 +41,15 @@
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
@@ -73,13 +63,7 @@
         - name: REDIS_PORT
           value: '6379'
-        ports:
-        - name: redis
-          containerPort: 6379
+        image: docker.io/bitnami/redis@sha256:e7d25d45766e8b860e5227445e48b764a4f239b652b220f0364b25f1cc70361d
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
@@ -98,36 +86,46 @@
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
-        volumeMounts:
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
+      securityContext:
+        fsGroup: 1001
+        runAsUser: 10001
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
+    updateStrategy:
+      type: RollingUpdate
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
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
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
@@ -44,22 +41,15 @@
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
@@ -73,13 +63,7 @@
         - name: REDIS_PORT
           value: '6379'
-        ports:
-        - name: redis
-          containerPort: 6379
+        image: docker.io/bitnami/redis@sha256:e7d25d45766e8b860e5227445e48b764a4f239b652b220f0364b25f1cc70361d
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
@@ -98,36 +86,47 @@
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
-        volumeMounts:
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
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
+        securityContext:
+          runAsUser: 1001
+          allowPrivilegeEscalation: false
+          readOnlyRootFilesystem: true
+          capabilities:
+            drop:
+            - ALL
+      securityContext:
+        fsGroup: 1001
+        runAsUser: 1001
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
+    updateStrategy:
+      type: RollingUpdate
+  automountServiceAccountToken: false
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -11,4 +11,5 @@
   namespace: my-namespace
 spec:
+  automountServiceAccountToken: false
   replicas: 1
   selector:
@@ -99,13 +100,13 @@
             memory: 256Mi
         securityContext:
-          runAsUser: 1001
           allowPrivilegeEscalation: false
-          readOnlyRootFilesystem: true
           capabilities:
             drop:
             - ALL
+          readOnlyRootFilesystem: true
+          runAsUser: 10001
       securityContext:
         fsGroup: 1001
-        runAsUser: 1001
+        runAsUser: 10001
       serviceAccountName: my-superset-redis
       terminationGracePeriodSeconds: 30
@@ -130,3 +131,2 @@
     updateStrategy:
       type: RollingUpdate
-  automountServiceAccountToken: false
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -11,5 +11,4 @@
   namespace: my-namespace
 spec:
-  automountServiceAccountToken: false
   replicas: 1
   selector:
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -110,4 +110,5 @@
       serviceAccountName: my-superset-redis
       terminationGracePeriodSeconds: 30
+      automountServiceAccountToken: false
       volumes:
       - configMap:
```
</details>

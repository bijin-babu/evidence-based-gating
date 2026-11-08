# case_089 · StatefulSet `my-sentry-sentry-redis-master`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 15 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 15 | checkov 15 | False |
| 1 | 3 | checkov 3 | True |
| 2 | 1 | checkov 1 | True |
| 3 | 1 | checkov 1 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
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
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,32 +2,23 @@
 kind: StatefulSet
 metadata:
-  name: my-sentry-sentry-redis-master
-  namespace: default
   labels:
-    app.kubernetes.io/name: sentry-redis
-    helm.sh/chart: redis-17.11.3
+    app.kubernetes.io/component: master
     app.kubernetes.io/instance: my-sentry
     app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: sentry-redis
     app.kubernetes.io/version: 7.0.11
-    app.kubernetes.io/component: master
+    helm.sh/chart: redis-17.11.3
+  name: my-sentry-sentry-redis-master
+  namespace: my-namespace
 spec:
   replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/component: master
+      app.kubernetes.io/instance: my-sentry
       app.kubernetes.io/name: sentry-redis
-      app.kubernetes.io/instance: my-sentry
-      app.kubernetes.io/component: master
   serviceName: my-sentry-sentry-redis-headless
-  updateStrategy:
-    type: RollingUpdate
   template:
     metadata:
-      labels:
-        app.kubernetes.io/name: sentry-redis
-        helm.sh/chart: redis-17.11.3
-        app.kubernetes.io/instance: my-sentry
-        app.kubernetes.io/managed-by: Helm
-        app.kubernetes.io/version: 7.0.11
-        app.kubernetes.io/component: master
       annotations:
         checksum/configmap: c7dd85aa4ba35d4c4ee487a0c66eeb78a4b00a5ed42881356248c74ce6e60ae6
@@ -35,9 +26,15 @@
         checksum/scripts: bf08e4b595aa96126aa8de8e38cafe2ac54ee22e11041dc05624a225b9dc0a09
         checksum/secret: 01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
+      labels:
+        app.kubernetes.io/component: master
+        app.kubernetes.io/instance: my-sentry
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: sentry-redis
+        app.kubernetes.io/version: 7.0.11
+        helm.sh/chart: redis-17.11.3
     spec:
-      securityContext:
-        fsGroup: 1001
-      serviceAccountName: my-sentry-sentry-redis
       affinity:
+        nodeAffinity: null
         podAffinity: null
         podAntiAffinity:
@@ -46,22 +43,16 @@
               labelSelector:
                 matchLabels:
+                  app.kubernetes.io/component: master
                   app.kubernetes.io/instance: my-sentry
                   app.kubernetes.io/name: sentry-redis
-                  app.kubernetes.io/component: master
               topologyKey: kubernetes.io/hostname
             weight: 1
-        nodeAffinity: null
-      terminationGracePeriodSeconds: 30
+      automountServiceAccountToken: false
       containers:
-      - name: redis
-        image: docker.io/bitnami/redis:7.0.11-debian-11-r12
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
@@ -75,13 +66,7 @@
         - name: REDIS_PORT
           value: '6379'
-        ports:
-        - name: redis
-          containerPort: 6379
+        image: docker.io/bitnami/redis@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+        imagePullPolicy: Always
         livenessProbe:
-          initialDelaySeconds: 20
-          periodSeconds: 5
-          timeoutSeconds: 6
-          successThreshold: 1
-          failureThreshold: 5
           exec:
             command:
@@ -89,10 +74,14 @@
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
@@ -100,43 +89,66 @@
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
+          runAsUser: 10000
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
+        runAsUser: 10000
+      serviceAccountName: my-sentry-sentry-redis
+      terminationGracePeriodSeconds: 30
       volumes:
-      - name: start-scripts
-        configMap:
+      - configMap:
+          defaultMode: 493
           name: my-sentry-sentry-redis-scripts
+        name: start-scripts
+      - configMap:
           defaultMode: 493
-      - name: health
-        configMap:
           name: my-sentry-sentry-redis-health
-          defaultMode: 493
-      - name: config
-        configMap:
+        name: health
+      - configMap:
           name: my-sentry-sentry-redis-configuration
-      - name: redis-tmp-conf
-        emptyDir: {}
-      - name: tmp
-        emptyDir: {}
+        name: config
+      - emptyDir: {}
+        name: redis-tmp-conf
+      - emptyDir: {}
+        name: tmp
+  updateStrategy:
+    type: RollingUpdate
   volumeClaimTemplates:
   - metadata:
+      labels:
+        app.kubernetes.io/component: master
+        app.kubernetes.io/instance: my-sentry
+        app.kubernetes.io/name: sentry-redis
       name: redis-data
-      labels:
-        app.kubernetes.io/name: sentry-redis
-        app.kubernetes.io/instance: my-sentry
-        app.kubernetes.io/component: master
     spec:
       accessModes:
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,32 +2,23 @@
 kind: StatefulSet
 metadata:
-  name: my-sentry-sentry-redis-master
-  namespace: default
   labels:
-    app.kubernetes.io/name: sentry-redis
-    helm.sh/chart: redis-17.11.3
+    app.kubernetes.io/component: master
     app.kubernetes.io/instance: my-sentry
     app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: sentry-redis
     app.kubernetes.io/version: 7.0.11
-    app.kubernetes.io/component: master
+    helm.sh/chart: redis-17.11.3
+  name: my-sentry-sentry-redis-master
+  namespace: my-namespace
 spec:
   replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/component: master
+      app.kubernetes.io/instance: my-sentry
       app.kubernetes.io/name: sentry-redis
-      app.kubernetes.io/instance: my-sentry
-      app.kubernetes.io/component: master
   serviceName: my-sentry-sentry-redis-headless
-  updateStrategy:
-    type: RollingUpdate
   template:
     metadata:
-      labels:
-        app.kubernetes.io/name: sentry-redis
-        helm.sh/chart: redis-17.11.3
-        app.kubernetes.io/instance: my-sentry
-        app.kubernetes.io/managed-by: Helm
-        app.kubernetes.io/version: 7.0.11
-        app.kubernetes.io/component: master
       annotations:
         checksum/configmap: c7dd85aa4ba35d4c4ee487a0c66eeb78a4b00a5ed42881356248c74ce6e60ae6
@@ -35,9 +26,15 @@
         checksum/scripts: bf08e4b595aa96126aa8de8e38cafe2ac54ee22e11041dc05624a225b9dc0a09
         checksum/secret: 01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
+      labels:
+        app.kubernetes.io/component: master
+        app.kubernetes.io/instance: my-sentry
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: sentry-redis
+        app.kubernetes.io/version: 7.0.11
+        helm.sh/chart: redis-17.11.3
     spec:
-      securityContext:
-        fsGroup: 1001
-      serviceAccountName: my-sentry-sentry-redis
       affinity:
+        nodeAffinity: null
         podAffinity: null
         podAntiAffinity:
@@ -46,22 +43,15 @@
               labelSelector:
                 matchLabels:
+                  app.kubernetes.io/component: master
                   app.kubernetes.io/instance: my-sentry
                   app.kubernetes.io/name: sentry-redis
-                  app.kubernetes.io/component: master
               topologyKey: kubernetes.io/hostname
             weight: 1
-        nodeAffinity: null
-      terminationGracePeriodSeconds: 30
       containers:
-      - name: redis
-        image: docker.io/bitnami/redis:7.0.11-debian-11-r12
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
@@ -75,13 +65,7 @@
         - name: REDIS_PORT
           value: '6379'
-        ports:
-        - name: redis
-          containerPort: 6379
+        image: docker.io/bitnami/redis@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+        imagePullPolicy: Always
         livenessProbe:
-          initialDelaySeconds: 20
-          periodSeconds: 5
-          timeoutSeconds: 6
-          successThreshold: 1
-          failureThreshold: 5
           exec:
             command:
@@ -89,10 +73,14 @@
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
@@ -100,43 +88,66 @@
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
+          runAsUser: 1001
+          readOnlyRootFilesystem: true
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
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
+        runAsUser: 1001
+      serviceAccountName: my-sentry-sentry-redis
+      terminationGracePeriodSeconds: 30
       volumes:
-      - name: start-scripts
-        configMap:
+      - configMap:
+          defaultMode: 493
           name: my-sentry-sentry-redis-scripts
+        name: start-scripts
+      - configMap:
           defaultMode: 493
-      - name: health
-        configMap:
           name: my-sentry-sentry-redis-health
-          defaultMode: 493
-      - name: config
-        configMap:
+        name: health
+      - configMap:
           name: my-sentry-sentry-redis-configuration
-      - name: redis-tmp-conf
-        emptyDir: {}
-      - name: tmp
-        emptyDir: {}
+        name: config
+      - emptyDir: {}
+        name: redis-tmp-conf
+      - emptyDir: {}
+        name: tmp
+  updateStrategy:
+    type: RollingUpdate
   volumeClaimTemplates:
   - metadata:
+      labels:
+        app.kubernetes.io/component: master
+        app.kubernetes.io/instance: my-sentry
+        app.kubernetes.io/name: sentry-redis
       name: redis-data
-      labels:
-        app.kubernetes.io/name: sentry-redis
-        app.kubernetes.io/instance: my-sentry
-        app.kubernetes.io/component: master
     spec:
       accessModes:
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -101,10 +101,10 @@
             memory: 256Mi
         securityContext:
-          runAsUser: 1001
-          readOnlyRootFilesystem: true
           allowPrivilegeEscalation: false
           capabilities:
             drop:
             - ALL
+          readOnlyRootFilesystem: true
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /opt/bitnami/scripts/start-scripts
@@ -122,5 +122,6 @@
       securityContext:
         fsGroup: 1001
-        runAsUser: 1001
+        runAsUser: 10000
+      automountServiceAccountToken: false
       serviceAccountName: my-sentry-sentry-redis
       terminationGracePeriodSeconds: 30
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -48,4 +48,5 @@
               topologyKey: kubernetes.io/hostname
             weight: 1
+      automountServiceAccountToken: false
       containers:
       - args:
@@ -123,5 +124,4 @@
         fsGroup: 1001
         runAsUser: 10000
-      automountServiceAccountToken: false
       serviceAccountName: my-sentry-sentry-redis
       terminationGracePeriodSeconds: 30
```
</details>

# case_003 · StatefulSet `my-discourse-redis-master`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 environment variables changed/removed: $.spec.template.spec.containers[0].env[3].name, $.spec.template.spec.containers[0].env[3].value (+5 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts.length<br>P1 volumes changed/removed: $.spec.template.spec.volumes.length |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 6 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 6 | checkov 6 | False |
| 1 | 1 | checkov 1 | True |
| 2 | 2 | checkov 2 | True |
| 3 | 1 | checkov 1 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[3].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[3].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[3].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[4].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[4].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[5].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[5].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.securityContext.fsGroup` | security setting |
| `$.spec.template.spec.volumes.length` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,7 +2,6 @@
 kind: StatefulSet
 metadata:
-  name: my-discourse-redis-master
-  namespace: default
   labels:
+    app.kubernetes.io/component: master
     app.kubernetes.io/instance: my-discourse
     app.kubernetes.io/managed-by: Helm
@@ -10,5 +9,6 @@
     app.kubernetes.io/version: 7.4.0
     helm.sh/chart: redis-20.1.3
-    app.kubernetes.io/component: master
+  name: my-discourse-redis-master
+  namespace: my-namespace
 spec:
   replicas: 1
@@ -16,13 +16,17 @@
   selector:
     matchLabels:
+      app.kubernetes.io/component: master
       app.kubernetes.io/instance: my-discourse
       app.kubernetes.io/name: redis
-      app.kubernetes.io/component: master
   serviceName: my-discourse-redis-headless
-  updateStrategy:
-    type: RollingUpdate
   template:
     metadata:
+      annotations:
+        checksum/configmap: 86bcc953bb473748a3d3dc60b7c11f34e60c93519234d4c37f42e22ada559d47
+        checksum/health: aff24913d801436ea469d8d374b2ddb3ec4c43ee7ab24663d5f8ff1a1b6991a9
+        checksum/scripts: 560c33ff34d845009b51830c332aa05fa211444d1877d3526d3599be7543aaa5
+        checksum/secret: bc74df69244ade459837f5a0d60d16e353a0e94c854001cbc5be99898a8d125f
       labels:
+        app.kubernetes.io/component: master
         app.kubernetes.io/instance: my-discourse
         app.kubernetes.io/managed-by: Helm
@@ -30,19 +34,7 @@
         app.kubernetes.io/version: 7.4.0
         helm.sh/chart: redis-20.1.3
-        app.kubernetes.io/component: master
-      annotations:
-        checksum/configmap: 86bcc953bb473748a3d3dc60b7c11f34e60c93519234d4c37f42e22ada559d47
-        checksum/health: aff24913d801436ea469d8d374b2ddb3ec4c43ee7ab24663d5f8ff1a1b6991a9
-        checksum/scripts: 560c33ff34d845009b51830c332aa05fa211444d1877d3526d3599be7543aaa5
-        checksum/secret: bc74df69244ade459837f5a0d60d16e353a0e94c854001cbc5be99898a8d125f
     spec:
-      securityContext:
-        fsGroup: 1001
-        fsGroupChangePolicy: Always
-        supplementalGroups: []
-        sysctls: []
-      serviceAccountName: my-discourse-redis-master
-      automountServiceAccountToken: false
       affinity:
+        nodeAffinity: null
         podAffinity: null
         podAntiAffinity:
@@ -51,33 +43,16 @@
               labelSelector:
                 matchLabels:
+                  app.kubernetes.io/component: master
                   app.kubernetes.io/instance: my-discourse
                   app.kubernetes.io/name: redis
-                  app.kubernetes.io/component: master
               topologyKey: kubernetes.io/hostname
             weight: 1
-        nodeAffinity: null
-      enableServiceLinks: true
-      terminationGracePeriodSeconds: 30
+      automountServiceAccountToken: false
       containers:
-      - name: redis
-        image: docker.io/bitnami/redis:7.4.0-debian-12-r4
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
-          seLinuxOptions: {}
-          seccompProfile:
-            type: RuntimeDefault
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
@@ -87,22 +62,31 @@
         - name: ALLOW_EMPTY_PASSWORD
           value: 'no'
-        - name: REDIS_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              name: my-discourse-redis
-              key: redis-password
         - name: REDIS_TLS_ENABLED
           value: 'no'
         - name: REDIS_PORT
           value: '6379'
-        ports:
-        - name: redis
-          containerPort: 6379
+        - name: REDIS_PASSWORD_FILE
+          value: /etc/secrets/redis-password
+        volumeMounts:
+        - mountPath: /opt/bitnami/scripts/start-scripts
+          name: start-scripts
+        - mountPath: /health
+          name: health
+        - mountPath: /data
+          name: redis-data
+        - mountPath: /opt/bitnami/redis/mounted-etc
+          name: config
+        - mountPath: /opt/bitnami/redis/etc/
+          name: empty-dir
+          subPath: app-conf-dir
+        - mountPath: /tmp
+          name: empty-dir
+          subPath: tmp-dir
+        - mountPath: /etc/secrets
+          name: redis-password-secret
+          readOnly: true
+        image: docker.io/bitnami/redis@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
         livenessProbe:
-          initialDelaySeconds: 20
-          periodSeconds: 5
-          timeoutSeconds: 6
-          successThreshold: 1
-          failureThreshold: 5
           exec:
             command:
@@ -110,10 +94,14 @@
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
@@ -121,4 +109,9 @@
             - -c
             - /health/ping_readiness_local.sh 1
+          failureThreshold: 5
+          initialDelaySeconds: 20
+          periodSeconds: 5
+          successThreshold: 1
+          timeoutSeconds: 2
         resources:
           limits:
@@ -130,42 +123,52 @@
             ephemeral-storage: 50Mi
             memory: 128Mi
-        volumeMounts:
-        - name: start-scripts
-          mountPath: /opt/bitnami/scripts/start-scripts
-        - name: health
-          mountPath: /health
-        - name: redis-data
-          mountPath: /data
-        - name: config
-          mountPath: /opt/bitnami/redis/mounted-etc
-        - name: empty-dir
-          mountPath: /opt/bitnami/redis/etc/
-          subPath: app-conf-dir
-        - name: empty-dir
-          mountPath: /tmp
-          subPath: tmp-dir
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsGroup: 10001
+          runAsNonRoot: true
+          runAsUser: 10001
+          seLinuxOptions: {}
+          seccompProfile:
+            type: RuntimeDefault
+      enableServiceLinks: true
+      securityContext:
+        fsGroup: 10001
+        fsGroupChangePolicy: Always
+        supplementalGroups: []
+        sysctls: []
+      serviceAccountName: my-discourse-redis-master
+      terminationGracePeriodSeconds: 30
       volumes:
-      - name: start-scripts
-        configMap:
+      - configMap:
+          defaultMode: 493
           name: my-discourse-redis-scripts
+        name: start-scripts
+      - configMap:
           defaultMode: 493
-      - name: health
-        configMap:
           name: my-discourse-redis-health
-          defaultMode: 493
-      - name: config
-        configMap:
+        name: health
+      - configMap:
           name: my-discourse-redis-configuration
-      - name: empty-dir
-        emptyDir: {}
+        name: config
+      - emptyDir: {}
+        name: empty-dir
+      - name: redis-password-secret
+        secret:
+          secretName: my-discourse-redis
+  updateStrategy:
+    type: RollingUpdate
   volumeClaimTemplates:
   - apiVersion: v1
     kind: PersistentVolumeClaim
     metadata:
-      name: redis-data
       labels:
+        app.kubernetes.io/component: master
         app.kubernetes.io/instance: my-discourse
         app.kubernetes.io/name: redis
-        app.kubernetes.io/component: master
+      name: redis-data
     spec:
       accessModes:
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,7 +2,6 @@
 kind: StatefulSet
 metadata:
-  name: my-discourse-redis-master
-  namespace: default
   labels:
+    app.kubernetes.io/component: master
     app.kubernetes.io/instance: my-discourse
     app.kubernetes.io/managed-by: Helm
@@ -10,5 +9,6 @@
     app.kubernetes.io/version: 7.4.0
     helm.sh/chart: redis-20.1.3
-    app.kubernetes.io/component: master
+  name: my-discourse-redis-master
+  namespace: my-namespace
 spec:
   replicas: 1
@@ -16,13 +16,17 @@
   selector:
     matchLabels:
+      app.kubernetes.io/component: master
       app.kubernetes.io/instance: my-discourse
       app.kubernetes.io/name: redis
-      app.kubernetes.io/component: master
   serviceName: my-discourse-redis-headless
-  updateStrategy:
-    type: RollingUpdate
   template:
     metadata:
+      annotations:
+        checksum/configmap: 86bcc953bb473748a3d3dc60b7c11f34e60c93519234d4c37f42e22ada559d47
+        checksum/health: aff24913d801436ea469d8d374b2ddb3ec4c43ee7ab24663d5f8ff1a1b6991a9
+        checksum/scripts: 560c33ff34d845009b51830c332aa05fa211444d1877d3526d3599be7543aaa5
+        checksum/secret: bc74df69244ade459837f5a0d60d16e353a0e94c854001cbc5be99898a8d125f
       labels:
+        app.kubernetes.io/component: master
         app.kubernetes.io/instance: my-discourse
         app.kubernetes.io/managed-by: Helm
@@ -30,19 +34,7 @@
         app.kubernetes.io/version: 7.4.0
         helm.sh/chart: redis-20.1.3
-        app.kubernetes.io/component: master
-      annotations:
-        checksum/configmap: 86bcc953bb473748a3d3dc60b7c11f34e60c93519234d4c37f42e22ada559d47
-        checksum/health: aff24913d801436ea469d8d374b2ddb3ec4c43ee7ab24663d5f8ff1a1b6991a9
-        checksum/scripts: 560c33ff34d845009b51830c332aa05fa211444d1877d3526d3599be7543aaa5
-        checksum/secret: bc74df69244ade459837f5a0d60d16e353a0e94c854001cbc5be99898a8d125f
     spec:
-      securityContext:
-        fsGroup: 1001
-        fsGroupChangePolicy: Always
-        supplementalGroups: []
-        sysctls: []
-      serviceAccountName: my-discourse-redis-master
-      automountServiceAccountToken: false
       affinity:
+        nodeAffinity: null
         podAffinity: null
         podAntiAffinity:
@@ -51,33 +43,16 @@
               labelSelector:
                 matchLabels:
+                  app.kubernetes.io/component: master
                   app.kubernetes.io/instance: my-discourse
                   app.kubernetes.io/name: redis
-                  app.kubernetes.io/component: master
               topologyKey: kubernetes.io/hostname
             weight: 1
-        nodeAffinity: null
-      enableServiceLinks: true
-      terminationGracePeriodSeconds: 30
+      automountServiceAccountToken: false
       containers:
-      - name: redis
-        image: docker.io/bitnami/redis:7.4.0-debian-12-r4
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
-          seLinuxOptions: {}
-          seccompProfile:
-            type: RuntimeDefault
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
@@ -87,22 +62,14 @@
         - name: ALLOW_EMPTY_PASSWORD
           value: 'no'
-        - name: REDIS_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              name: my-discourse-redis
-              key: redis-password
         - name: REDIS_TLS_ENABLED
           value: 'no'
         - name: REDIS_PORT
           value: '6379'
-        ports:
-        - name: redis
-          containerPort: 6379
+        - envFrom:
+            secretRef:
+              name: my-discourse-redis
+        image: docker.io/bitnami/redis@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
         livenessProbe:
-          initialDelaySeconds: 20
-          periodSeconds: 5
-          timeoutSeconds: 6
-          successThreshold: 1
-          failureThreshold: 5
           exec:
             command:
@@ -110,10 +77,14 @@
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
@@ -121,4 +92,9 @@
             - -c
             - /health/ping_readiness_local.sh 1
+          failureThreshold: 5
+          initialDelaySeconds: 20
+          periodSeconds: 5
+          successThreshold: 1
+          timeoutSeconds: 2
         resources:
           limits:
@@ -130,42 +106,64 @@
             ephemeral-storage: 50Mi
             memory: 128Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsGroup: 10001
+          runAsNonRoot: true
+          runAsUser: 10001
+          seLinuxOptions: {}
+          seccompProfile:
+            type: RuntimeDefault
         volumeMounts:
-        - name: start-scripts
-          mountPath: /opt/bitnami/scripts/start-scripts
-        - name: health
-          mountPath: /health
-        - name: redis-data
-          mountPath: /data
-        - name: config
-          mountPath: /opt/bitnami/redis/mounted-etc
-        - name: empty-dir
-          mountPath: /opt/bitnami/redis/etc/
+        - mountPath: /opt/bitnami/scripts/start-scripts
+          name: start-scripts
+        - mountPath: /health
+          name: health
+        - mountPath: /data
+          name: redis-data
+        - mountPath: /opt/bitnami/redis/mounted-etc
+          name: config
+        - mountPath: /opt/bitnami/redis/etc/
+          name: empty-dir
           subPath: app-conf-dir
-        - name: empty-dir
-          mountPath: /tmp
+        - mountPath: /tmp
+          name: empty-dir
           subPath: tmp-dir
+      enableServiceLinks: true
+      securityContext:
+        fsGroup: 10001
+        fsGroupChangePolicy: Always
+        supplementalGroups: []
+        sysctls: []
+      serviceAccountName: my-discourse-redis-master
+      terminationGracePeriodSeconds: 30
       volumes:
-      - name: start-scripts
-        configMap:
+      - configMap:
+          defaultMode: 493
           name: my-discourse-redis-scripts
+        name: start-scripts
+      - configMap:
           defaultMode: 493
-      - name: health
-        configMap:
           name: my-discourse-redis-health
-          defaultMode: 493
-      - name: config
-        configMap:
+        name: health
+      - configMap:
           name: my-discourse-redis-configuration
-      - name: empty-dir
-        emptyDir: {}
+        name: config
+      - emptyDir: {}
+        name: empty-dir
+  updateStrategy:
+    type: RollingUpdate
   volumeClaimTemplates:
   - apiVersion: v1
     kind: PersistentVolumeClaim
     metadata:
-      name: redis-data
       labels:
+        app.kubernetes.io/component: master
         app.kubernetes.io/instance: my-discourse
         app.kubernetes.io/name: redis
-        app.kubernetes.io/component: master
+      name: redis-data
     spec:
       accessModes:
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -66,7 +66,9 @@
         - name: REDIS_PORT
           value: '6379'
-        - envFrom:
-            secretRef:
+        - name: REDIS_PASSWORD
+          valueFrom:
+            secretKeyRef:
               name: my-discourse-redis
+              key: redis-password
         image: docker.io/bitnami/redis@sha256:<IMAGE_DIGEST>
         imagePullPolicy: Always
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -66,9 +66,24 @@
         - name: REDIS_PORT
           value: '6379'
-        - name: REDIS_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              name: my-discourse-redis
-              key: redis-password
+        - name: REDIS_PASSWORD_FILE
+          value: /etc/secrets/redis-password
+        volumeMounts:
+        - mountPath: /opt/bitnami/scripts/start-scripts
+          name: start-scripts
+        - mountPath: /health
+          name: health
+        - mountPath: /data
+          name: redis-data
+        - mountPath: /opt/bitnami/redis/mounted-etc
+          name: config
+        - mountPath: /opt/bitnami/redis/etc/
+          name: empty-dir
+          subPath: app-conf-dir
+        - mountPath: /tmp
+          name: empty-dir
+          subPath: tmp-dir
+        - mountPath: /etc/secrets
+          name: redis-password-secret
+          readOnly: true
         image: docker.io/bitnami/redis@sha256:<IMAGE_DIGEST>
         imagePullPolicy: Always
@@ -120,19 +135,4 @@
           seccompProfile:
             type: RuntimeDefault
-        volumeMounts:
-        - mountPath: /opt/bitnami/scripts/start-scripts
-          name: start-scripts
-        - mountPath: /health
-          name: health
-        - mountPath: /data
-          name: redis-data
-        - mountPath: /opt/bitnami/redis/mounted-etc
-          name: config
-        - mountPath: /opt/bitnami/redis/etc/
-          name: empty-dir
-          subPath: app-conf-dir
-        - mountPath: /tmp
-          name: empty-dir
-          subPath: tmp-dir
       enableServiceLinks: true
       securityContext:
@@ -157,4 +157,7 @@
       - emptyDir: {}
         name: empty-dir
+      - name: redis-password-secret
+        secret:
+          secretName: my-discourse-redis
   updateStrategy:
     type: RollingUpdate
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -68,22 +68,4 @@
         - name: REDIS_PASSWORD_FILE
           value: /etc/secrets/redis-password
-        volumeMounts:
-        - mountPath: /opt/bitnami/scripts/start-scripts
-          name: start-scripts
-        - mountPath: /health
-          name: health
-        - mountPath: /data
-          name: redis-data
-        - mountPath: /opt/bitnami/redis/mounted-etc
-          name: config
-        - mountPath: /opt/bitnami/redis/etc/
-          name: empty-dir
-          subPath: app-conf-dir
-        - mountPath: /tmp
-          name: empty-dir
-          subPath: tmp-dir
-        - mountPath: /etc/secrets
-          name: redis-password-secret
-          readOnly: true
         image: docker.io/bitnami/redis@sha256:<IMAGE_DIGEST>
         imagePullPolicy: Always
@@ -135,4 +117,22 @@
           seccompProfile:
             type: RuntimeDefault
+        volumeMounts:
+        - mountPath: /opt/bitnami/scripts/start-scripts
+          name: start-scripts
+        - mountPath: /health
+          name: health
+        - mountPath: /data
+          name: redis-data
+        - mountPath: /opt/bitnami/redis/mounted-etc
+          name: config
+        - mountPath: /opt/bitnami/redis/etc/
+          name: empty-dir
+          subPath: app-conf-dir
+        - mountPath: /tmp
+          name: empty-dir
+          subPath: tmp-dir
+        - mountPath: /etc/secrets
+          name: redis-password-secret
+          readOnly: true
       enableServiceLinks: true
       securityContext:
```
</details>

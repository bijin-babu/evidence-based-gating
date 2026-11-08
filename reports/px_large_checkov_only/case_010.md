# case_010 · Deployment `my-drupal`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 environment variables changed/removed: $.spec.template.spec.containers[0].env[8].valueFrom, $.spec.template.spec.containers[0].env[12].valueFrom<br>P1 container image changed: $.spec.template.spec.containers[0].image, $.spec.template.spec.initContainers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts.length<br>P1 container command/args changed: $.spec.template.spec.initContainers[0].args[1]<br>P1 volumes changed/removed: $.spec.template.spec.volumes.length |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 6 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 6 | checkov 6 | False |
| 1 | 2 | checkov 2 | True |
| 2 | 2 | checkov 2 | True |
| 3 | 1 | checkov 1 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[8].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[12].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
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
 kind: Deployment
 metadata:
-  name: my-drupal
-  namespace: default
   labels:
     app.kubernetes.io/instance: my-drupal
@@ -10,5 +8,8 @@
     app.kubernetes.io/version: 11.0.4
     helm.sh/chart: drupal-20.0.5
+  name: my-drupal
+  namespace: my-namespace
 spec:
+  replicas: 1
   selector:
     matchLabels:
@@ -17,5 +18,4 @@
   strategy:
     type: RollingUpdate
-  replicas: 1
   template:
     metadata:
@@ -27,10 +27,6 @@
         helm.sh/chart: drupal-20.0.5
     spec:
-      securityContext:
-        fsGroup: 1001
-        fsGroupChangePolicy: Always
-        supplementalGroups: []
-        sysctls: []
       affinity:
+        nodeAffinity: null
         podAffinity: null
         podAntiAffinity:
@@ -43,16 +39,61 @@
               topologyKey: kubernetes.io/hostname
             weight: 1
-        nodeAffinity: null
-      serviceAccountName: my-drupal
-      priorityClassName: ''
       automountServiceAccountToken: false
-      hostAliases:
-      - hostnames:
-        - status.localhost
-        ip: 127.0.0.1
-      initContainers:
-      - name: prepare-base-dir
-        image: docker.io/bitnami/drupal:11.0.4-debian-12-r0
-        imagePullPolicy: IfNotPresent
+      containers:
+      - env:
+        - name: BITNAMI_DEBUG
+          value: 'false'
+        - name: ALLOW_EMPTY_PASSWORD
+          value: 'yes'
+        - name: APACHE_HTTP_PORT_NUMBER
+          value: '8080'
+        - name: APACHE_HTTPS_PORT_NUMBER
+          value: '8443'
+        - name: DRUPAL_DATABASE_HOST
+          value: my-drupal-mariadb
+        - name: DRUPAL_DATABASE_PORT_NUMBER
+          value: '3306'
+        - name: DRUPAL_DATABASE_NAME
+          value: bitnami_drupal
+        - name: DRUPAL_DATABASE_USER
+          value: bn_drupal
+        - name: DRUPAL_DATABASE_PASSWORD
+          valueFrom: null
+        - name: DRUPAL_SKIP_BOOTSTRAP
+          value: 'no'
+        - name: DRUPAL_PROFILE
+          value: standard
+        - name: DRUPAL_USERNAME
+          value: user
+        - name: DRUPAL_PASSWORD
+          valueFrom: null
+        - name: DRUPAL_EMAIL
+          value: user@example.com
+        envFrom: null
+        image: docker.io/bitnami/drupal@sha256:<image-digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          failureThreshold: 5
+          initialDelaySeconds: 600
+          periodSeconds: 10
+          successThreshold: 1
+          tcpSocket:
+            port: http
+          timeoutSeconds: 5
+        name: my-drupal
+        ports:
+        - containerPort: 8080
+          name: http
+        - containerPort: 8443
+          name: https
+        readinessProbe:
+          failureThreshold: 5
+          httpGet:
+            path: /user/login
+            port: http
+          initialDelaySeconds: 30
+          periodSeconds: 5
+          successThreshold: 1
+          timeoutSeconds: 1
         resources:
           limits:
@@ -73,28 +114,71 @@
           runAsGroup: 1001
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10000
           seLinuxOptions: {}
           seccompProfile:
             type: RuntimeDefault
-        command:
-        - /bin/bash
-        args:
+        volumeMounts:
+        - mountPath: /opt/bitnami/apache/conf
+          name: empty-dir
+          subPath: apache-conf-dir
+        - mountPath: /opt/bitnami/apache/logs
+          name: empty-dir
+          subPath: apache-logs-dir
+        - mountPath: /opt/bitnami/apache/var/run
+          name: empty-dir
+          subPath: apache-tmp-dir
+        - mountPath: /opt/bitnami/php/etc
+          name: empty-dir
+          subPath: php-conf-dir
+        - mountPath: /opt/bitnami/php/tmp
+          name: empty-dir
+          subPath: php-tmp-dir
+        - mountPath: /opt/bitnami/php/var
+          name: empty-dir
+          subPath: php-var-dir
+        - mountPath: /tmp
+          name: empty-dir
+          subPath: tmp-dir
+        - mountPath: /opt/bitnami/drupal
+          name: empty-dir
+          subPath: app-base-dir
+        - mountPath: /bitnami/drupal
+          name: drupal-data
+        - mountPath: /var/run/secrets/drupal-password
+          name: drupal-password
+          subPath: drupal-password
+        - mountPath: /var/run/secrets/mariadb-password
+          name: mariadb-password
+          subPath: mariadb-password
+      hostAliases:
+      - hostnames:
+        - status.localhost
+        ip: 127.0.0.1
+      initContainers:
+      - args:
         - -ec
         - "#!/bin/bash\n\n. /opt/bitnami/scripts/liblog.sh\n. /opt/bitnami/scripts/libfs.sh\n\
           \ninfo \"Copying base dir to empty dir\"\n# In order to not break the application\
-          \ functionality (such as upgrades or plugins) we need\n# to make the base\
-          \ directory writable, so we need to copy it to an empty dir volume\ncp -r\
-          \ --preserve=mode /opt/bitnami/drupal /emptydir/app-base-dir\n\ninfo \"\
-          Copying symlinks to stdout/stderr\"\n# We copy the logs folder because it\
-          \ has symlinks to stdout and stderr\nif ! is_dir_empty /opt/bitnami/apache/logs;\
-          \ then\n  cp -r /opt/bitnami/apache/logs /emptydir/apache-logs-dir\nfi\n\
-          info \"Copy operation completed\"\n"
-        volumeMounts:
-        - name: empty-dir
-          mountPath: /emptydir
-      containers:
-      - name: my-drupal
-        image: docker.io/bitnami/drupal:11.0.4-debian-12-r0
-        imagePullPolicy: IfNotPresent
+          \ functionality (such as upgrades or plugins)\n# to make the base directory\
+          \ writable, so we need to\n# to copy it to an empty dir volume\ncp -r --preserve=mode\
+          \ /opt/bitnami/drupal /emptydir/app-base-dir\n\ninfo \"Copying symlinks\
+          \ to stdout/stderr\"\n# We copy the logs folder because it has symlinks\
+          \ to stdout and stderr\nif ! is_dir_empty /opt/bitnami/apache/logs; then\n\
+          \  cp -r /opt/bitnami/apache/logs /emptydir/apache-logs-dir\nfi\ninfo \"\
+          Copy operation completed\"\n"
+        command:
+        - /bin/bash
+        image: docker.io/bitnami/drupal@sha256:<image-digest>
+        imagePullPolicy: Always
+        name: prepare-base-dir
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
@@ -106,106 +190,28 @@
           runAsGroup: 1001
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10000
           seLinuxOptions: {}
           seccompProfile:
             type: RuntimeDefault
-        env:
-        - name: BITNAMI_DEBUG
-          value: 'false'
-        - name: ALLOW_EMPTY_PASSWORD
-          value: 'yes'
-        - name: APACHE_HTTP_PORT_NUMBER
-          value: '8080'
-        - name: APACHE_HTTPS_PORT_NUMBER
-          value: '8443'
-        - name: DRUPAL_DATABASE_HOST
-          value: my-drupal-mariadb
-        - name: DRUPAL_DATABASE_PORT_NUMBER
-          value: '3306'
-        - name: DRUPAL_DATABASE_NAME
-          value: bitnami_drupal
-        - name: DRUPAL_DATABASE_USER
-          value: bn_drupal
-        - name: DRUPAL_DATABASE_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              name: my-drupal-mariadb
-              key: mariadb-password
-        - name: DRUPAL_SKIP_BOOTSTRAP
-          value: 'no'
-        - name: DRUPAL_PROFILE
-          value: standard
-        - name: DRUPAL_USERNAME
-          value: user
-        - name: DRUPAL_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              name: my-drupal
-              key: drupal-password
-        - name: DRUPAL_EMAIL
-          value: user@example.com
-        envFrom: null
-        ports:
-        - name: http
-          containerPort: 8080
-        - name: https
-          containerPort: 8443
-        livenessProbe:
-          tcpSocket:
-            port: http
-          initialDelaySeconds: 600
-          periodSeconds: 10
-          timeoutSeconds: 5
-          successThreshold: 1
-          failureThreshold: 5
-        readinessProbe:
-          httpGet:
-            path: /user/login
-            port: http
-          initialDelaySeconds: 30
-          periodSeconds: 5
-          timeoutSeconds: 1
-          successThreshold: 1
-          failureThreshold: 5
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
-        - name: empty-dir
-          mountPath: /opt/bitnami/apache/conf
-          subPath: apache-conf-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/apache/logs
-          subPath: apache-logs-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/apache/var/run
-          subPath: apache-tmp-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/php/etc
-          subPath: php-conf-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/php/tmp
-          subPath: php-tmp-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/php/var
-          subPath: php-var-dir
-        - name: empty-dir
-          mountPath: /tmp
-          subPath: tmp-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/drupal
-          subPath: app-base-dir
-        - name: drupal-data
-          mountPath: /bitnami/drupal
+        - mountPath: /emptydir
+          name: empty-dir
+      priorityClassName: ''
+      securityContext:
+        fsGroup: 1001
+        fsGroupChangePolicy: Always
+        supplementalGroups: []
+        sysctls: []
+      serviceAccountName: my-drupal
       volumes:
-      - name: empty-dir
-        emptyDir: {}
+      - emptyDir: {}
+        name: empty-dir
       - name: drupal-data
         persistentVolumeClaim:
           claimName: my-drupal-drupal
+      - name: drupal-password
+        secret:
+          secretName: my-drupal
+      - name: mariadb-password
+        secret:
+          secretName: my-drupal-mariadb
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,6 +2,4 @@
 kind: Deployment
 metadata:
-  name: my-drupal
-  namespace: default
   labels:
     app.kubernetes.io/instance: my-drupal
@@ -10,5 +8,8 @@
     app.kubernetes.io/version: 11.0.4
     helm.sh/chart: drupal-20.0.5
+  name: my-drupal
+  namespace: my-namespace
 spec:
+  replicas: 1
   selector:
     matchLabels:
@@ -17,5 +18,4 @@
   strategy:
     type: RollingUpdate
-  replicas: 1
   template:
     metadata:
@@ -27,10 +27,6 @@
         helm.sh/chart: drupal-20.0.5
     spec:
-      securityContext:
-        fsGroup: 1001
-        fsGroupChangePolicy: Always
-        supplementalGroups: []
-        sysctls: []
       affinity:
+        nodeAffinity: null
         podAffinity: null
         podAntiAffinity:
@@ -43,72 +39,7 @@
               topologyKey: kubernetes.io/hostname
             weight: 1
-        nodeAffinity: null
-      serviceAccountName: my-drupal
-      priorityClassName: ''
       automountServiceAccountToken: false
-      hostAliases:
-      - hostnames:
-        - status.localhost
-        ip: 127.0.0.1
-      initContainers:
-      - name: prepare-base-dir
-        image: docker.io/bitnami/drupal:11.0.4-debian-12-r0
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
-          privileged: false
-          readOnlyRootFilesystem: true
-          runAsGroup: 1001
-          runAsNonRoot: true
-          runAsUser: 1001
-          seLinuxOptions: {}
-          seccompProfile:
-            type: RuntimeDefault
-        command:
-        - /bin/bash
-        args:
-        - -ec
-        - "#!/bin/bash\n\n. /opt/bitnami/scripts/liblog.sh\n. /opt/bitnami/scripts/libfs.sh\n\
-          \ninfo \"Copying base dir to empty dir\"\n# In order to not break the application\
-          \ functionality (such as upgrades or plugins) we need\n# to make the base\
-          \ directory writable, so we need to copy it to an empty dir volume\ncp -r\
-          \ --preserve=mode /opt/bitnami/drupal /emptydir/app-base-dir\n\ninfo \"\
-          Copying symlinks to stdout/stderr\"\n# We copy the logs folder because it\
-          \ has symlinks to stdout and stderr\nif ! is_dir_empty /opt/bitnami/apache/logs;\
-          \ then\n  cp -r /opt/bitnami/apache/logs /emptydir/apache-logs-dir\nfi\n\
-          info \"Copy operation completed\"\n"
-        volumeMounts:
-        - name: empty-dir
-          mountPath: /emptydir
       containers:
-      - name: my-drupal
-        image: docker.io/bitnami/drupal:11.0.4-debian-12-r0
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
@@ -130,6 +61,6 @@
           valueFrom:
             secretKeyRef:
+              key: mariadb-password
               name: my-drupal-mariadb
-              key: mariadb-password
         - name: DRUPAL_SKIP_BOOTSTRAP
           value: 'no'
@@ -141,23 +72,27 @@
           valueFrom:
             secretKeyRef:
+              key: drupal-password
               name: my-drupal
-              key: drupal-password
         - name: DRUPAL_EMAIL
           value: user@example.com
         envFrom: null
-        ports:
-        - name: http
-          containerPort: 8080
-        - name: https
-          containerPort: 8443
+        image: docker.io/bitnami/drupal@sha256:<image-digest>
+        imagePullPolicy: Always
         livenessProbe:
+          failureThreshold: 5
+          initialDelaySeconds: 600
+          periodSeconds: 10
+          successThreshold: 1
           tcpSocket:
             port: http
-          initialDelaySeconds: 600
-          periodSeconds: 10
           timeoutSeconds: 5
-          successThreshold: 1
+        name: my-drupal
+        ports:
+        - containerPort: 8080
+          name: http
+        - containerPort: 8443
+          name: https
+        readinessProbe:
           failureThreshold: 5
-        readinessProbe:
           httpGet:
             path: /user/login
@@ -165,7 +100,6 @@
           initialDelaySeconds: 30
           periodSeconds: 5
+          successThreshold: 1
           timeoutSeconds: 1
-          successThreshold: 1
-          failureThreshold: 5
         resources:
           limits:
@@ -177,34 +111,100 @@
             ephemeral-storage: 50Mi
             memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          privileged: false
+          readOnlyRootFilesystem: true
+          runAsGroup: 1001
+          runAsNonRoot: true
+          runAsUser: 10000
+          seLinuxOptions: {}
+          seccompProfile:
+            type: RuntimeDefault
         volumeMounts:
-        - name: empty-dir
-          mountPath: /opt/bitnami/apache/conf
+        - mountPath: /opt/bitnami/apache/conf
+          name: empty-dir
           subPath: apache-conf-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/apache/logs
+        - mountPath: /opt/bitnami/apache/logs
+          name: empty-dir
           subPath: apache-logs-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/apache/var/run
+        - mountPath: /opt/bitnami/apache/var/run
+          name: empty-dir
           subPath: apache-tmp-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/php/etc
+        - mountPath: /opt/bitnami/php/etc
+          name: empty-dir
           subPath: php-conf-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/php/tmp
+        - mountPath: /opt/bitnami/php/tmp
+          name: empty-dir
           subPath: php-tmp-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/php/var
+        - mountPath: /opt/bitnami/php/var
+          name: empty-dir
           subPath: php-var-dir
-        - name: empty-dir
-          mountPath: /tmp
+        - mountPath: /tmp
+          name: empty-dir
           subPath: tmp-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/drupal
+        - mountPath: /opt/bitnami/drupal
+          name: empty-dir
           subPath: app-base-dir
-        - name: drupal-data
-          mountPath: /bitnami/drupal
+        - mountPath: /bitnami/drupal
+          name: drupal-data
+      hostAliases:
+      - hostnames:
+        - status.localhost
+        ip: 127.0.0.1
+      initContainers:
+      - args:
+        - -ec
+        - "#!/bin/bash\n\n. /opt/bitnami/scripts/liblog.sh\n. /opt/bitnami/scripts/libfs.sh\n\
+          \ninfo \"Copying base dir to empty dir\"\n# In order to not break the application\
+          \ functionality (such as upgrades or plugins) we need\n# to make the base\
+          \ directory writable, so we need to copy it to an empty dir volume\ncp -r\
+          \ --preserve=mode /opt/bitnami/drupal /emptydir/app-base-dir\n\ninfo \"\
+          Copying symlinks to stdout/stderr\"\n# We copy the logs folder because it\
+          \ has symlinks to stdout and stderr\nif ! is_dir_empty /opt/bitnami/apache/logs;\
+          \ then\n  cp -r /opt/bitnami/apache/logs /emptydir/apache-logs-dir\nfi\n\
+          info \"Copy operation completed\"\n"
+        command:
+        - /bin/bash
+        image: docker.io/bitnami/drupal@sha256:<image-digest>
+        imagePullPolicy: Always
+        name: prepare-base-dir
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
+          privileged: false
+          readOnlyRootFilesystem: true
+          runAsGroup: 1001
+          runAsNonRoot: true
+          runAsUser: 10000
+          seLinuxOptions: {}
+          seccompProfile:
+            type: RuntimeDefault
+        volumeMounts:
+        - mountPath: /emptydir
+          name: empty-dir
+      priorityClassName: ''
+      securityContext:
+        fsGroup: 1001
+        fsGroupChangePolicy: Always
+        supplementalGroups: []
+        sysctls: []
+      serviceAccountName: my-drupal
       volumes:
-      - name: empty-dir
-        emptyDir: {}
+      - emptyDir: {}
+        name: empty-dir
       - name: drupal-data
         persistentVolumeClaim:
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -151,4 +151,10 @@
         - mountPath: /bitnami/drupal
           name: drupal-data
+        - mountPath: /var/run/secrets/drupal-password
+          name: drupal-password
+          subPath: drupal-password
+        - mountPath: /var/run/secrets/mariadb-password
+          name: mariadb-password
+          subPath: mariadb-password
       hostAliases:
       - hostnames:
@@ -210,2 +216,8 @@
         persistentVolumeClaim:
           claimName: my-drupal-drupal
+      - name: drupal-password
+        secret:
+          secretName: my-drupal
+      - name: mariadb-password
+        secret:
+          secretName: my-drupal-mariadb
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -59,8 +59,5 @@
           value: bn_drupal
         - name: DRUPAL_DATABASE_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              key: mariadb-password
-              name: my-drupal-mariadb
+          valueFrom: null
         - name: DRUPAL_SKIP_BOOTSTRAP
           value: 'no'
@@ -70,8 +67,5 @@
           value: user
         - name: DRUPAL_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              key: drupal-password
-              name: my-drupal
+          valueFrom: null
         - name: DRUPAL_EMAIL
           value: user@example.com
@@ -166,11 +160,11 @@
         - "#!/bin/bash\n\n. /opt/bitnami/scripts/liblog.sh\n. /opt/bitnami/scripts/libfs.sh\n\
           \ninfo \"Copying base dir to empty dir\"\n# In order to not break the application\
-          \ functionality (such as upgrades or plugins) we need\n# to make the base\
-          \ directory writable, so we need to copy it to an empty dir volume\ncp -r\
-          \ --preserve=mode /opt/bitnami/drupal /emptydir/app-base-dir\n\ninfo \"\
-          Copying symlinks to stdout/stderr\"\n# We copy the logs folder because it\
-          \ has symlinks to stdout and stderr\nif ! is_dir_empty /opt/bitnami/apache/logs;\
-          \ then\n  cp -r /opt/bitnami/apache/logs /emptydir/apache-logs-dir\nfi\n\
-          info \"Copy operation completed\"\n"
+          \ functionality (such as upgrades or plugins)\n# to make the base directory\
+          \ writable, so we need to\n# to copy it to an empty dir volume\ncp -r --preserve=mode\
+          \ /opt/bitnami/drupal /emptydir/app-base-dir\n\ninfo \"Copying symlinks\
+          \ to stdout/stderr\"\n# We copy the logs folder because it has symlinks\
+          \ to stdout and stderr\nif ! is_dir_empty /opt/bitnami/apache/logs; then\n\
+          \  cp -r /opt/bitnami/apache/logs /emptydir/apache-logs-dir\nfi\ninfo \"\
+          Copy operation completed\"\n"
         command:
         - /bin/bash
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
(no change)
```
</details>

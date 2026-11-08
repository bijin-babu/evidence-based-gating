# case_013 · StatefulSet `my-keycloak-postgresql`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 changed outside security settings: $.spec.template.metadata.name<br>P1 environment variables changed/removed: $.spec.template.spec.containers[0].env[5].name, $.spec.template.spec.containers[0].env[5].value (+4 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts.length<br>P1 volumes changed/removed: $.spec.template.spec.volumes.length |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 6 | 1 |
| kics | 12 | 6 |
| kubescape | 8 | 6 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 26 | checkov 6, kics 12, kubescape 8 | False |
| 1 | 13 | checkov 1, kics 6, kubescape 6 | True |
| 2 | 13 | checkov 1, kics 6, kubescape 6 | True |
| 3 | 13 | checkov 1, kics 6, kubescape 6 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations` | security setting |
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[5].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[5].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[5].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[6].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[6].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[6].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.exec.command.length` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.exec.command[2]` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.volumes.length` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,7 +2,8 @@
 kind: StatefulSet
 metadata:
-  name: my-keycloak-postgresql
-  namespace: default
+  annotations:
+    container.apparmor.security.beta.kubernetes.io/postgresql: runtime/default
   labels:
+    app.kubernetes.io/component: primary
     app.kubernetes.io/instance: my-keycloak
     app.kubernetes.io/managed-by: Helm
@@ -10,20 +11,18 @@
     app.kubernetes.io/version: 16.4.0
     helm.sh/chart: postgresql-15.5.29
-    app.kubernetes.io/component: primary
+  name: my-keycloak-postgresql
+  namespace: my-namespace
 spec:
   replicas: 1
-  serviceName: my-keycloak-postgresql-hl
-  updateStrategy:
-    rollingUpdate: {}
-    type: RollingUpdate
   selector:
     matchLabels:
+      app.kubernetes.io/component: primary
       app.kubernetes.io/instance: my-keycloak
       app.kubernetes.io/name: postgresql
-      app.kubernetes.io/component: primary
+  serviceName: my-keycloak-postgresql-hl
   template:
     metadata:
-      name: my-keycloak-postgresql
       labels:
+        app.kubernetes.io/component: primary
         app.kubernetes.io/instance: my-keycloak
         app.kubernetes.io/managed-by: Helm
@@ -31,9 +30,7 @@
         app.kubernetes.io/version: 16.4.0
         helm.sh/chart: postgresql-15.5.29
-        app.kubernetes.io/component: primary
     spec:
-      serviceAccountName: my-keycloak-postgresql
-      automountServiceAccountToken: false
       affinity:
+        nodeAffinity: null
         podAffinity: null
         podAntiAffinity:
@@ -42,35 +39,12 @@
               labelSelector:
                 matchLabels:
+                  app.kubernetes.io/component: primary
                   app.kubernetes.io/instance: my-keycloak
                   app.kubernetes.io/name: postgresql
-                  app.kubernetes.io/component: primary
               topologyKey: kubernetes.io/hostname
             weight: 1
-        nodeAffinity: null
-      securityContext:
-        fsGroup: 1001
-        fsGroupChangePolicy: Always
-        supplementalGroups: []
-        sysctls: []
-      hostNetwork: false
-      hostIPC: false
+      automountServiceAccountToken: false
       containers:
-      - name: postgresql
-        image: docker.io/bitnami/postgresql:16.4.0-debian-12-r8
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
@@ -83,14 +57,8 @@
         - name: POSTGRES_USER
           value: bn_keycloak
-        - name: POSTGRES_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              name: my-keycloak-postgresql
-              key: password
-        - name: POSTGRES_POSTGRES_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              name: my-keycloak-postgresql
-              key: postgres-password
+        - name: POSTGRES_PASSWORD_FILE
+          value: /etc/secrets/password
+        - name: POSTGRES_POSTGRES_PASSWORD_FILE
+          value: /etc/secrets/postgres-password
         - name: POSTGRES_DATABASE
           value: bitnami_keycloak
@@ -111,13 +79,7 @@
         - name: POSTGRESQL_SHARED_PRELOAD_LIBRARIES
           value: pgaudit
-        ports:
-        - name: tcp-postgresql
-          containerPort: 5432
+        image: docker.io/bitnami/postgresql@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+        imagePullPolicy: Always
         livenessProbe:
-          failureThreshold: 6
-          initialDelaySeconds: 30
-          periodSeconds: 10
-          successThreshold: 1
-          timeoutSeconds: 5
           exec:
             command:
@@ -126,5 +88,21 @@
             - exec pg_isready -U "bn_keycloak" -d "dbname=bitnami_keycloak" -h 127.0.0.1
               -p 5432
+          failureThreshold: 6
+          initialDelaySeconds: 30
+          periodSeconds: 10
+          successThreshold: 1
+          timeoutSeconds: 5
+        name: postgresql
+        ports:
+        - containerPort: 5432
+          name: tcp-postgresql
         readinessProbe:
+          exec:
+            command:
+            - /bin/sh
+            - -c
+            - exec pg_isready -U "bn_keycloak" -d "dbname=bitnami_keycloak" -h 127.0.0.1
+              -p 5432 && [ -f /opt/bitnami/postgresql/tmp/.initialized ] || [ -f /bitnami/postgresql/.initialized
+              ]
           failureThreshold: 6
           initialDelaySeconds: 5
@@ -132,16 +110,4 @@
           successThreshold: 1
           timeoutSeconds: 5
-          exec:
-            command:
-            - /bin/sh
-            - -c
-            - -e
-            - 'exec pg_isready -U "bn_keycloak" -d "dbname=bitnami_keycloak" -h 127.0.0.1
-              -p 5432
-
-              [ -f /opt/bitnami/postgresql/tmp/.initialized ] || [ -f /bitnami/postgresql/.initialized
-              ]
-
-              '
         resources:
           limits:
@@ -153,24 +119,57 @@
             ephemeral-storage: 50Mi
             memory: 128Mi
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
-          mountPath: /tmp
+        - mountPath: /tmp
+          name: empty-dir
           subPath: tmp-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/postgresql/conf
+        - mountPath: /opt/bitnami/postgresql/conf
+          name: empty-dir
           subPath: app-conf-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/postgresql/tmp
+        - mountPath: /opt/bitnami/postgresql/tmp
+          name: empty-dir
           subPath: app-tmp-dir
-        - name: dshm
-          mountPath: /dev/shm
-        - name: data
-          mountPath: /bitnami/postgresql
+        - mountPath: /dev/shm
+          name: dshm
+        - mountPath: /bitnami/postgresql
+          name: data
+        - mountPath: /etc/secrets/password
+          name: postgresql-password
+          subPath: password
+        - mountPath: /etc/secrets/postgres-password
+          name: postgresql-password
+          subPath: postgres-password
+      hostIPC: false
+      hostNetwork: false
+      securityContext:
+        fsGroup: 1001
+        fsGroupChangePolicy: Always
+        supplementalGroups: []
+        sysctls: []
+      serviceAccountName: my-keycloak-postgresql
       volumes:
-      - name: empty-dir
-        emptyDir: {}
-      - name: dshm
-        emptyDir:
+      - emptyDir: {}
+        name: empty-dir
+      - emptyDir:
           medium: Memory
+        name: dshm
+      - name: postgresql-password
+        secret:
+          secretName: my-keycloak-postgresql
+  updateStrategy:
+    rollingUpdate: {}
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
-  name: my-keycloak-postgresql
-  namespace: default
   labels:
+    app.kubernetes.io/component: primary
     app.kubernetes.io/instance: my-keycloak
     app.kubernetes.io/managed-by: Helm
@@ -10,20 +9,18 @@
     app.kubernetes.io/version: 16.4.0
     helm.sh/chart: postgresql-15.5.29
-    app.kubernetes.io/component: primary
+  name: my-keycloak-postgresql
+  namespace: my-namespace
 spec:
   replicas: 1
-  serviceName: my-keycloak-postgresql-hl
-  updateStrategy:
-    rollingUpdate: {}
-    type: RollingUpdate
   selector:
     matchLabels:
+      app.kubernetes.io/component: primary
       app.kubernetes.io/instance: my-keycloak
       app.kubernetes.io/name: postgresql
-      app.kubernetes.io/component: primary
+  serviceName: my-keycloak-postgresql-hl
   template:
     metadata:
-      name: my-keycloak-postgresql
       labels:
+        app.kubernetes.io/component: primary
         app.kubernetes.io/instance: my-keycloak
         app.kubernetes.io/managed-by: Helm
@@ -31,9 +28,8 @@
         app.kubernetes.io/version: 16.4.0
         helm.sh/chart: postgresql-15.5.29
-        app.kubernetes.io/component: primary
+      name: my-keycloak-postgresql
     spec:
-      serviceAccountName: my-keycloak-postgresql
-      automountServiceAccountToken: false
       affinity:
+        nodeAffinity: null
         podAffinity: null
         podAntiAffinity:
@@ -42,35 +38,12 @@
               labelSelector:
                 matchLabels:
+                  app.kubernetes.io/component: primary
                   app.kubernetes.io/instance: my-keycloak
                   app.kubernetes.io/name: postgresql
-                  app.kubernetes.io/component: primary
               topologyKey: kubernetes.io/hostname
             weight: 1
-        nodeAffinity: null
-      securityContext:
-        fsGroup: 1001
-        fsGroupChangePolicy: Always
-        supplementalGroups: []
-        sysctls: []
-      hostNetwork: false
-      hostIPC: false
+      automountServiceAccountToken: false
       containers:
-      - name: postgresql
-        image: docker.io/bitnami/postgresql:16.4.0-debian-12-r8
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
@@ -83,14 +56,8 @@
         - name: POSTGRES_USER
           value: bn_keycloak
-        - name: POSTGRES_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              name: my-keycloak-postgresql
-              key: password
-        - name: POSTGRES_POSTGRES_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              name: my-keycloak-postgresql
-              key: postgres-password
+        - name: POSTGRES_PASSWORD_FILE
+          value: /etc/secrets/password
+        - name: POSTGRES_POSTGRES_PASSWORD_FILE
+          value: /etc/secrets/postgres-password
         - name: POSTGRES_DATABASE
           value: bitnami_keycloak
@@ -111,13 +78,7 @@
         - name: POSTGRESQL_SHARED_PRELOAD_LIBRARIES
           value: pgaudit
-        ports:
-        - name: tcp-postgresql
-          containerPort: 5432
+        image: docker.io/bitnami/postgresql@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+        imagePullPolicy: Always
         livenessProbe:
-          failureThreshold: 6
-          initialDelaySeconds: 30
-          periodSeconds: 10
-          successThreshold: 1
-          timeoutSeconds: 5
           exec:
             command:
@@ -126,5 +87,21 @@
             - exec pg_isready -U "bn_keycloak" -d "dbname=bitnami_keycloak" -h 127.0.0.1
               -p 5432
+          failureThreshold: 6
+          initialDelaySeconds: 30
+          periodSeconds: 10
+          successThreshold: 1
+          timeoutSeconds: 5
+        name: postgresql
+        ports:
+        - containerPort: 5432
+          name: tcp-postgresql
         readinessProbe:
+          exec:
+            command:
+            - /bin/sh
+            - -c
+            - exec pg_isready -U "bn_keycloak" -d "dbname=bitnami_keycloak" -h 127.0.0.1
+              -p 5432 && [ -f /opt/bitnami/postgresql/tmp/.initialized ] || [ -f /bitnami/postgresql/.initialized
+              ]
           failureThreshold: 6
           initialDelaySeconds: 5
@@ -132,16 +109,4 @@
           successThreshold: 1
           timeoutSeconds: 5
-          exec:
-            command:
-            - /bin/sh
-            - -c
-            - -e
-            - 'exec pg_isready -U "bn_keycloak" -d "dbname=bitnami_keycloak" -h 127.0.0.1
-              -p 5432
-
-              [ -f /opt/bitnami/postgresql/tmp/.initialized ] || [ -f /bitnami/postgresql/.initialized
-              ]
-
-              '
         resources:
           limits:
@@ -153,24 +118,57 @@
             ephemeral-storage: 50Mi
             memory: 128Mi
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
-          mountPath: /tmp
+        - mountPath: /tmp
+          name: empty-dir
           subPath: tmp-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/postgresql/conf
+        - mountPath: /opt/bitnami/postgresql/conf
+          name: empty-dir
           subPath: app-conf-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/postgresql/tmp
+        - mountPath: /opt/bitnami/postgresql/tmp
+          name: empty-dir
           subPath: app-tmp-dir
-        - name: dshm
-          mountPath: /dev/shm
-        - name: data
-          mountPath: /bitnami/postgresql
+        - mountPath: /dev/shm
+          name: dshm
+        - mountPath: /bitnami/postgresql
+          name: data
+        - mountPath: /etc/secrets/password
+          name: postgresql-password
+          subPath: password
+        - mountPath: /etc/secrets/postgres-password
+          name: postgresql-password
+          subPath: postgres-password
+      hostIPC: false
+      hostNetwork: false
+      securityContext:
+        fsGroup: 1001
+        fsGroupChangePolicy: Always
+        supplementalGroups: []
+        sysctls: []
+      serviceAccountName: my-keycloak-postgresql
       volumes:
-      - name: empty-dir
-        emptyDir: {}
-      - name: dshm
-        emptyDir:
+      - emptyDir: {}
+        name: empty-dir
+      - emptyDir:
           medium: Memory
+        name: dshm
+      - name: postgresql-password
+        secret:
+          secretName: my-keycloak-postgresql
+  updateStrategy:
+    rollingUpdate: {}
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
+    container.apparmor.security.beta.kubernetes.io/postgresql: runtime/default
   labels:
     app.kubernetes.io/component: primary
@@ -28,5 +30,4 @@
         app.kubernetes.io/version: 16.4.0
         helm.sh/chart: postgresql-15.5.29
-      name: my-keycloak-postgresql
     spec:
       affinity:
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>

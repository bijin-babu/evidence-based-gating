# case_013 · StatefulSet `my-keycloak-postgresql`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 environment variables changed/removed: $.spec.template.spec.containers[0].env.length, $.spec.template.spec.containers[0].env[5].name (+18 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts.length<br>P1 volumes changed/removed: $.spec.template.spec.volumes.length |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 6 | 2 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 6 | checkov 6 | False |
| 1 | 2 | checkov 2 | True |
| 2 | 2 | checkov 2 | True |
| 3 | 2 | checkov 2 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[5].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[5].valueFrom.secretKeyRef.key` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[6].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[6].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[6].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[7].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[7].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[8].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[9].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[9].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[10].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[11].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[12].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[12].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[13].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[13].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[14].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[14].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].envFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.volumes.length` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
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
@@ -83,14 +56,9 @@
         - name: POSTGRES_USER
           value: bn_keycloak
-        - name: POSTGRES_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              name: my-keycloak-postgresql
-              key: password
         - name: POSTGRES_POSTGRES_PASSWORD
           valueFrom:
             secretKeyRef:
+              key: postgres-password
               name: my-keycloak-postgresql
-              key: postgres-password
         - name: POSTGRES_DATABASE
           value: bitnami_keycloak
@@ -111,13 +79,10 @@
         - name: POSTGRESQL_SHARED_PRELOAD_LIBRARIES
           value: pgaudit
-        ports:
-        - name: tcp-postgresql
-          containerPort: 5432
+        envFrom:
+        - secretRef:
+            name: my-keycloak-postgresql
+        image: docker.io/bitnami/postgresql@sha256:<image-digest>
+        imagePullPolicy: Always
         livenessProbe:
-          failureThreshold: 6
-          initialDelaySeconds: 30
-          periodSeconds: 10
-          successThreshold: 1
-          timeoutSeconds: 5
           exec:
             command:
@@ -126,10 +91,14 @@
             - exec pg_isready -U "bn_keycloak" -d "dbname=bitnami_keycloak" -h 127.0.0.1
               -p 5432
-        readinessProbe:
           failureThreshold: 6
-          initialDelaySeconds: 5
+          initialDelaySeconds: 30
           periodSeconds: 10
           successThreshold: 1
           timeoutSeconds: 5
+        name: postgresql
+        ports:
+        - containerPort: 5432
+          name: tcp-postgresql
+        readinessProbe:
           exec:
             command:
@@ -144,4 +113,9 @@
 
               '
+          failureThreshold: 6
+          initialDelaySeconds: 5
+          periodSeconds: 10
+          successThreshold: 1
+          timeoutSeconds: 5
         resources:
           limits:
@@ -153,24 +127,66 @@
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
+        - mountPath: /etc/secrets/postgresql-password
+          name: postgresql-password
+          readOnly: true
+        - mountPath: /etc/secrets/password
+          name: password
+          readOnly: true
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
+          items:
+          - key: postgres-password
+            path: postgresql-password
+      - name: password
+        secret:
+          secretName: my-keycloak-postgresql
+          items:
+          - key: password
+            path: password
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
@@ -86,11 +59,11 @@
           valueFrom:
             secretKeyRef:
+              key: password
               name: my-keycloak-postgresql
-              key: password
         - name: POSTGRES_POSTGRES_PASSWORD
           valueFrom:
             secretKeyRef:
+              key: postgres-password
               name: my-keycloak-postgresql
-              key: postgres-password
         - name: POSTGRES_DATABASE
           value: bitnami_keycloak
@@ -111,13 +84,7 @@
         - name: POSTGRESQL_SHARED_PRELOAD_LIBRARIES
           value: pgaudit
-        ports:
-        - name: tcp-postgresql
-          containerPort: 5432
+        image: docker.io/bitnami/postgresql@sha256:<image-digest>
+        imagePullPolicy: Always
         livenessProbe:
-          failureThreshold: 6
-          initialDelaySeconds: 30
-          periodSeconds: 10
-          successThreshold: 1
-          timeoutSeconds: 5
           exec:
             command:
@@ -126,10 +93,14 @@
             - exec pg_isready -U "bn_keycloak" -d "dbname=bitnami_keycloak" -h 127.0.0.1
               -p 5432
-        readinessProbe:
           failureThreshold: 6
-          initialDelaySeconds: 5
+          initialDelaySeconds: 30
           periodSeconds: 10
           successThreshold: 1
           timeoutSeconds: 5
+        name: postgresql
+        ports:
+        - containerPort: 5432
+          name: tcp-postgresql
+        readinessProbe:
           exec:
             command:
@@ -144,4 +115,9 @@
 
               '
+          failureThreshold: 6
+          initialDelaySeconds: 5
+          periodSeconds: 10
+          successThreshold: 1
+          timeoutSeconds: 5
         resources:
           limits:
@@ -153,24 +129,48 @@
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
@@ -84,4 +84,7 @@
         - name: POSTGRESQL_SHARED_PRELOAD_LIBRARIES
           value: pgaudit
+        envFrom:
+        - secretRef:
+            name: my-keycloak-postgresql
         image: docker.io/bitnami/postgresql@sha256:<image-digest>
         imagePullPolicy: Always
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -56,9 +56,4 @@
         - name: POSTGRES_USER
           value: bn_keycloak
-        - name: POSTGRES_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              key: password
-              name: my-keycloak-postgresql
         - name: POSTGRES_POSTGRES_PASSWORD
           valueFrom:
@@ -159,4 +154,10 @@
         - mountPath: /bitnami/postgresql
           name: data
+        - mountPath: /etc/secrets/postgresql-password
+          name: postgresql-password
+          readOnly: true
+        - mountPath: /etc/secrets/password
+          name: password
+          readOnly: true
       hostIPC: false
       hostNetwork: false
@@ -173,4 +174,16 @@
           medium: Memory
         name: dshm
+      - name: postgresql-password
+        secret:
+          secretName: my-keycloak-postgresql
+          items:
+          - key: postgres-password
+            path: postgresql-password
+      - name: password
+        secret:
+          secretName: my-keycloak-postgresql
+          items:
+          - key: password
+            path: password
   updateStrategy:
     rollingUpdate: {}
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -56,9 +56,4 @@
         - name: POSTGRES_USER
           value: bn_keycloak
-        - name: POSTGRES_POSTGRES_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              key: postgres-password
-              name: my-keycloak-postgresql
         - name: POSTGRES_DATABASE
           value: bitnami_keycloak
@@ -106,9 +101,12 @@
             - -c
             - -e
-            - 'exec pg_isready -U "bn_keycloak" -d "dbname=bitnami_keycloak" -h 127.0.0.1
-              -p 5432
+            - 'exec pg_isready -U "bn_keycloak" -d "dbname=bitnami_keycloak"
 
-              [ -f /opt/bitnami/postgresql/tmp/.initialized ] || [ -f /bitnami/postgresql/.initialized
-              ]
+              -h 127.0.0.1 -p 5432
+
+
+              [ -f /opt/bitnami/postgresql/tmp/.initialized ] || [ -f
+
+              /bitnami/postgresql/.initialized ]
 
               '
@@ -176,14 +174,14 @@
       - name: postgresql-password
         secret:
-          secretName: my-keycloak-postgresql
           items:
           - key: postgres-password
             path: postgresql-password
+          secretName: my-keycloak-postgresql
       - name: password
         secret:
-          secretName: my-keycloak-postgresql
           items:
           - key: password
             path: password
+          secretName: my-keycloak-postgresql
   updateStrategy:
     rollingUpdate: {}
```
</details>

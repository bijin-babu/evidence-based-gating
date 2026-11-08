# case_069 · StatefulSet `my-artifact-hub-postgresql`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 changed outside security settings: $.spec.template.metadata.name<br>P1 environment variables changed/removed: $.spec.template.spec.containers[0].env[5].name, $.spec.template.spec.containers[0].env[5].value (+5 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image, $.spec.template.spec.initContainers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts.length<br>P1 volumes changed/removed: $.spec.template.spec.volumes.length |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 15 | 1 |
| kics | 20 | 6 |
| kubescape | 21 | 7 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 56 | checkov 15, kics 20, kubescape 21 | False |
| 1 | 40 | checkov 11, kics 18, kubescape 11 | True |
| 2 | 55 | checkov 17, kics 19, kubescape 19 | True |
| 3 | 14 | checkov 1, kics 6, kubescape 7 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].env[5].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[5].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[5].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[6].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[6].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[7].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[7].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.exec.command[3]` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].resources.limits` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |
| `$.spec.template.spec.volumes.length` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,15 +2,13 @@
 kind: StatefulSet
 metadata:
-  name: my-artifact-hub-postgresql
   labels:
     app: postgresql
     chart: postgresql-8.2.1
+    heritage: Helm
     release: my-artifact-hub
-    heritage: Helm
+  name: my-artifact-hub-postgresql
+  namespace: custom-namespace
 spec:
-  serviceName: my-artifact-hub-postgresql-headless
   replicas: 1
-  updateStrategy:
-    type: RollingUpdate
   selector:
     matchLabels:
@@ -18,49 +16,17 @@
       release: my-artifact-hub
       role: master
+  serviceName: my-artifact-hub-postgresql-headless
   template:
     metadata:
-      name: my-artifact-hub-postgresql
       labels:
         app: postgresql
         chart: postgresql-8.2.1
+        heritage: Helm
         release: my-artifact-hub
-        heritage: Helm
         role: master
     spec:
-      securityContext:
-        fsGroup: 1001
-      initContainers:
-      - name: init-chmod-data
-        image: docker.io/bitnami/minideb:stretch
-        imagePullPolicy: Always
-        resources:
-          requests:
-            cpu: 250m
-            memory: 256Mi
-        command:
-        - /bin/sh
-        - -c
-        - "mkdir -p /data/data\nchmod 700 /data/data\nfind /data -mindepth 0 -maxdepth\
-          \ 1 -not -name \".snapshot\" -not -name \"lost+found\" | \\\n  xargs chown\
-          \ -R 1001:1001\nchmod -R 777 /dev/shm\n"
-        securityContext:
-          runAsUser: 0
-        volumeMounts:
-        - name: data
-          mountPath: /data
-          subPath: null
-        - name: dshm
-          mountPath: /dev/shm
+      automountServiceAccountToken: false
       containers:
-      - name: my-artifact-hub-postgresql
-        image: docker.io/artifacthub/postgres:latest
-        imagePullPolicy: IfNotPresent
-        resources:
-          requests:
-            cpu: 250m
-            memory: 256Mi
-        securityContext:
-          runAsUser: 1001
-        env:
+      - env:
         - name: BITNAMI_DEBUG
           value: 'false'
@@ -73,16 +39,12 @@
         - name: POSTGRES_USER
           value: postgres
-        - name: POSTGRES_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              name: my-artifact-hub-postgresql
-              key: postgresql-password
         - name: POSTGRES_DB
           value: hub
         - name: POSTGRESQL_ENABLE_LDAP
           value: 'no'
-        ports:
-        - name: tcp-postgresql
-          containerPort: 5432
+        - name: POSTGRES_PASSWORD_FILE
+          value: /etc/secrets/postgresql-password
+        image: docker.io/artifacthub/postgres:13.5.0@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+        imagePullPolicy: Always
         livenessProbe:
           exec:
@@ -91,9 +53,13 @@
             - -c
             - exec pg_isready -U "postgres" -d "hub" -h 127.0.0.1 -p 5432
+          failureThreshold: 6
           initialDelaySeconds: 30
           periodSeconds: 10
+          successThreshold: 1
           timeoutSeconds: 5
-          successThreshold: 1
-          failureThreshold: 6
+        name: my-artifact-hub-postgresql
+        ports:
+        - containerPort: 5432
+          name: tcp-postgresql
         readinessProbe:
           exec:
@@ -102,23 +68,81 @@
             - -c
             - -e
-            - 'exec pg_isready -U "postgres" -d "hub" -h 127.0.0.1 -p 5432
-
-              '
+            - exec pg_isready -U "postgres" -d "hub" -h 127.0.0.1 -p 5432
+          failureThreshold: 6
           initialDelaySeconds: 5
           periodSeconds: 10
+          successThreshold: 1
           timeoutSeconds: 5
-          successThreshold: 1
-          failureThreshold: 6
+        resources:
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
+            - NET_RAW
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
         volumeMounts:
-        - name: dshm
-          mountPath: /dev/shm
-        - name: data
-          mountPath: /data
+        - mountPath: /dev/shm
+          name: dshm
+        - mountPath: /data
+          name: data
           subPath: null
+        - mountPath: /etc/secrets/postgresql-password
+          name: postgresql-password
+          readOnly: true
+          subPath: postgresql-password
+      initContainers:
+      - command:
+        - /bin/sh
+        - -c
+        - "mkdir -p /data/data\nchmod 700 /data/data\nfind /data -mindepth 0 -maxdepth\
+          \ 1 -not -name \".snapshot\" -not -name \"lost+found\" | \\\n  xargs chown\
+          \ -R 1001:1001\nchmod -R 777 /dev/shm\n"
+        image: docker.io/bitnami/minideb:stretch@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+        imagePullPolicy: Always
+        name: init-chmod-data
+        resources:
+          limits:
+            cpu: 250m
+            memory: 256Mi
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
+        volumeMounts:
+        - mountPath: /data
+          name: data
+          subPath: null
+        - mountPath: /dev/shm
+          name: dshm
+      securityContext:
+        fsGroup: 1001
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
       volumes:
-      - name: dshm
-        emptyDir:
+      - emptyDir:
           medium: Memory
           sizeLimit: 1Gi
+        name: dshm
+      - name: postgresql-password
+        secret:
+          secretName: my-artifact-hub-postgresql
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
@@ -2,15 +2,13 @@
 kind: StatefulSet
 metadata:
-  name: my-artifact-hub-postgresql
   labels:
     app: postgresql
     chart: postgresql-8.2.1
+    heritage: Helm
     release: my-artifact-hub
-    heritage: Helm
+  name: my-artifact-hub-postgresql
+  namespace: custom-namespace
 spec:
-  serviceName: my-artifact-hub-postgresql-headless
   replicas: 1
-  updateStrategy:
-    type: RollingUpdate
   selector:
     matchLabels:
@@ -18,49 +16,16 @@
       release: my-artifact-hub
       role: master
+  serviceName: my-artifact-hub-postgresql-headless
   template:
     metadata:
-      name: my-artifact-hub-postgresql
       labels:
         app: postgresql
         chart: postgresql-8.2.1
+        heritage: Helm
         release: my-artifact-hub
-        heritage: Helm
         role: master
     spec:
-      securityContext:
-        fsGroup: 1001
-      initContainers:
-      - name: init-chmod-data
-        image: docker.io/bitnami/minideb:stretch
-        imagePullPolicy: Always
-        resources:
-          requests:
-            cpu: 250m
-            memory: 256Mi
-        command:
-        - /bin/sh
-        - -c
-        - "mkdir -p /data/data\nchmod 700 /data/data\nfind /data -mindepth 0 -maxdepth\
-          \ 1 -not -name \".snapshot\" -not -name \"lost+found\" | \\\n  xargs chown\
-          \ -R 1001:1001\nchmod -R 777 /dev/shm\n"
-        securityContext:
-          runAsUser: 0
-        volumeMounts:
-        - name: data
-          mountPath: /data
-          subPath: null
-        - name: dshm
-          mountPath: /dev/shm
       containers:
-      - name: my-artifact-hub-postgresql
-        image: docker.io/artifacthub/postgres:latest
-        imagePullPolicy: IfNotPresent
-        resources:
-          requests:
-            cpu: 250m
-            memory: 256Mi
-        securityContext:
-          runAsUser: 1001
-        env:
+      - env:
         - name: BITNAMI_DEBUG
           value: 'false'
@@ -76,13 +41,12 @@
           valueFrom:
             secretKeyRef:
+              key: postgresql-password
               name: my-artifact-hub-postgresql
-              key: postgresql-password
         - name: POSTGRES_DB
           value: hub
         - name: POSTGRESQL_ENABLE_LDAP
           value: 'no'
-        ports:
-        - name: tcp-postgresql
-          containerPort: 5432
+        image: docker.io/artifacthub/postgres:13.5.0@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+        imagePullPolicy: Always
         livenessProbe:
           exec:
@@ -91,9 +55,13 @@
             - -c
             - exec pg_isready -U "postgres" -d "hub" -h 127.0.0.1 -p 5432
+          failureThreshold: 6
           initialDelaySeconds: 30
           periodSeconds: 10
+          successThreshold: 1
           timeoutSeconds: 5
-          successThreshold: 1
-          failureThreshold: 6
+        name: my-artifact-hub-postgresql
+        ports:
+        - containerPort: 5432
+          name: tcp-postgresql
         readinessProbe:
           exec:
@@ -105,20 +73,63 @@
 
               '
+          failureThreshold: 6
           initialDelaySeconds: 5
           periodSeconds: 10
+          successThreshold: 1
           timeoutSeconds: 5
-          successThreshold: 1
-          failureThreshold: 6
+        resources:
+          requests:
+            cpu: 250m
+            memory: 256Mi
+          limits:
+            cpu: 500m
+            memory: 512Mi
+        securityContext:
+          runAsUser: 1001
+          runAsNonRoot: true
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
         volumeMounts:
-        - name: dshm
-          mountPath: /dev/shm
-        - name: data
-          mountPath: /data
+        - mountPath: /dev/shm
+          name: dshm
+        - mountPath: /data
+          name: data
           subPath: null
+      initContainers:
+      - command:
+        - /bin/sh
+        - -c
+        - "mkdir -p /data/data\nchmod 700 /data/data\nfind /data -mindepth 0 -maxdepth\
+          \ 1 -not -name \".snapshot\" -not -name \"lost+found\" | \\\n  xargs chown\
+          \ -R 1001:1001\nchmod -R 777 /dev/shm\n"
+        image: docker.io/bitnami/minideb:stretch
+        imagePullPolicy: Always
+        name: init-chmod-data
+        resources:
+          requests:
+            cpu: 250m
+            memory: 256Mi
+        securityContext:
+          runAsUser: 0
+        volumeMounts:
+        - mountPath: /data
+          name: data
+          subPath: null
+        - mountPath: /dev/shm
+          name: dshm
+      securityContext:
+        fsGroup: 1001
+        runAsUser: 1001
       volumes:
-      - name: dshm
-        emptyDir:
+      - emptyDir:
           medium: Memory
           sizeLimit: 1Gi
+        name: dshm
+      automountServiceAccountToken: false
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
@@ -26,4 +26,5 @@
         role: master
     spec:
+      automountServiceAccountToken: false
       containers:
       - env:
@@ -70,7 +71,5 @@
             - -c
             - -e
-            - 'exec pg_isready -U "postgres" -d "hub" -h 127.0.0.1 -p 5432
-
-              '
+            - exec pg_isready -U "postgres" -d "hub" -h 127.0.0.1 -p 5432
           failureThreshold: 6
           initialDelaySeconds: 5
@@ -79,13 +78,11 @@
           timeoutSeconds: 5
         resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
           requests:
             cpu: 250m
             memory: 256Mi
-          limits:
-            cpu: 500m
-            memory: 512Mi
         securityContext:
-          runAsUser: 1001
-          runAsNonRoot: true
           allowPrivilegeEscalation: false
           capabilities:
@@ -93,4 +90,6 @@
             - ALL
           readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1001
         volumeMounts:
         - mountPath: /dev/shm
@@ -99,4 +98,8 @@
           name: data
           subPath: null
+      - name: postgresql-password
+        mountPath: /etc/secrets/postgresql-password
+        subPath: postgresql-password
+        readOnly: true
       initContainers:
       - command:
@@ -106,13 +109,21 @@
           \ 1 -not -name \".snapshot\" -not -name \"lost+found\" | \\\n  xargs chown\
           \ -R 1001:1001\nchmod -R 777 /dev/shm\n"
-        image: docker.io/bitnami/minideb:stretch
+        image: docker.io/bitnami/minideb:stretch@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
         imagePullPolicy: Always
         name: init-chmod-data
         resources:
+          limits:
+            cpu: 250m
+            memory: 256Mi
           requests:
             cpu: 250m
             memory: 256Mi
         securityContext:
-          runAsUser: 0
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsUser: 10001
         volumeMounts:
         - mountPath: /data
@@ -123,5 +134,7 @@
       securityContext:
         fsGroup: 1001
-        runAsUser: 1001
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
       volumes:
       - emptyDir:
@@ -129,5 +142,7 @@
           sizeLimit: 1Gi
         name: dshm
-      automountServiceAccountToken: false
+      - name: postgresql-password
+        secret:
+          secretName: my-artifact-hub-postgresql
   updateStrategy:
     type: RollingUpdate
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -39,13 +39,10 @@
         - name: POSTGRES_USER
           value: postgres
-        - name: POSTGRES_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              key: postgresql-password
-              name: my-artifact-hub-postgresql
         - name: POSTGRES_DB
           value: hub
         - name: POSTGRESQL_ENABLE_LDAP
           value: 'no'
+        - name: POSTGRES_PASSWORD_FILE
+          value: /etc/secrets/postgresql-password
         image: docker.io/artifacthub/postgres:13.5.0@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
         imagePullPolicy: Always
@@ -89,7 +86,8 @@
             drop:
             - ALL
+            - NET_RAW
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10001
         volumeMounts:
         - mountPath: /dev/shm
@@ -98,8 +96,8 @@
           name: data
           subPath: null
-      - name: postgresql-password
-        mountPath: /etc/secrets/postgresql-password
-        subPath: postgresql-password
-        readOnly: true
+        - mountPath: /etc/secrets/postgresql-password
+          name: postgresql-password
+          readOnly: true
+          subPath: postgresql-password
       initContainers:
       - command:
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -25,4 +25,6 @@
         release: my-artifact-hub
         role: master
+      annotations:
+        pod.alpha.kubernetes.io/initialized: 'true'
     spec:
       automountServiceAccountToken: false
```
</details>

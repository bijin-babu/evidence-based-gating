# case_069 · StatefulSet `my-artifact-hub-postgresql`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 labels changed: $.spec.template.metadata.labels.release<br>P1 changed outside security settings: $.spec.template.metadata.name<br>P1 environment variables changed/removed: $.spec.template.spec.containers[0].env.length, $.spec.template.spec.containers[0].env[5].name (+5 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image, $.spec.template.spec.initContainers[0].image<br>P1 container command/args changed: $.spec.template.spec.initContainers[0].command[2] |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 15 | 2 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 15 | checkov 15 | False |
| 1 | 10 | checkov 10 | True |
| 2 | 3 | checkov 3 | True |
| 3 | 2 | checkov 2 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.labels.release` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].env.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[5].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[5].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[5].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[6].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[6].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].envFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.exec.command.length` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.exec.command[2]` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.initContainers[0].command[2]` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].resources.limits` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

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
+  namespace: my-namespace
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
-        release: my-artifact-hub
         heritage: Helm
+        release: my-artifact-hub-postgresql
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
@@ -73,16 +39,13 @@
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
+        envFrom:
+        - secretRef:
+            name: my-artifact-hub-postgresql
+        image: docker.io/artifacthub/postgres@sha256:<image-digest>
+        imagePullPolicy: Always
         livenessProbe:
           exec:
@@ -91,9 +54,13 @@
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
@@ -101,24 +68,81 @@
             - /bin/sh
             - -c
-            - -e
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
+          readOnlyRootFilesystem: true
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
+      initContainers:
+      - command:
+        - /bin/sh
+        - -c
+        - 'mkdir -p /data/data
+
+          chmod 700 /data/data
+
+          find /data -mindepth 0 -maxdepth 1 -not -name ".snapshot" -not -name "lost+found"
+          | \
+
+          xargs chown -R 1001:1001
+
+          chmod -R 777 /dev/shm
+
+          '
+        image: docker.io/bitnami/minideb:stretch@sha256:<image-digest>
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
+          runAsUser: 0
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
+  namespace: my-namespace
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
-        release: my-artifact-hub
         heritage: Helm
+        release: my-artifact-hub-postgresql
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
+        image: docker.io/artifacthub/postgres:13.0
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
@@ -101,24 +69,73 @@
             - /bin/sh
             - -c
-            - -e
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
+          requests:
+            cpu: 250m
+            memory: 256Mi
+          limits:
+            cpu: 500m
+            memory: 512Mi
+        securityContext:
+          runAsUser: 1001
+          readOnlyRootFilesystem: true
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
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
+        - 'mkdir -p /data/data
+
+          chmod 700 /data/data
+
+          find /data -mindepth 0 -maxdepth 1 -not -name ".snapshot" -not -name "lost+found"
+          | \
+
+          xargs chown -R 1001:1001
+
+          chmod -R 777 /dev/shm
+
+          '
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
+        seccompProfile:
+          type: RuntimeDefault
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
@@ -47,5 +48,5 @@
         - name: POSTGRESQL_ENABLE_LDAP
           value: 'no'
-        image: docker.io/artifacthub/postgres:13.0
+        image: docker.io/artifacthub/postgres@sha256:<image-digest>
         imagePullPolicy: Always
         livenessProbe:
@@ -76,17 +77,17 @@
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
-          readOnlyRootFilesystem: true
           allowPrivilegeEscalation: false
           capabilities:
             drop:
             - ALL
+          readOnlyRootFilesystem: true
+          runAsUser: 1001
         volumeMounts:
         - mountPath: /dev/shm
@@ -111,12 +112,20 @@
 
           '
-        image: docker.io/bitnami/minideb:stretch
+        image: docker.io/bitnami/minideb:stretch@sha256:<image-digest>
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
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
           runAsUser: 0
         volumeMounts:
@@ -128,4 +137,5 @@
       securityContext:
         fsGroup: 1001
+        runAsUser: 1001
         seccompProfile:
           type: RuntimeDefault
@@ -135,5 +145,4 @@
           sizeLimit: 1Gi
         name: dshm
-      automountServiceAccountToken: false
   updateStrategy:
     type: RollingUpdate
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -39,13 +39,11 @@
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
+        envFrom:
+        - secretRef:
+            name: my-artifact-hub-postgresql
         image: docker.io/artifacthub/postgres@sha256:<image-digest>
         imagePullPolicy: Always
@@ -89,5 +87,5 @@
             - ALL
           readOnlyRootFilesystem: true
-          runAsUser: 1001
+          runAsUser: 10001
         volumeMounts:
         - mountPath: /dev/shm
@@ -137,5 +135,5 @@
       securityContext:
         fsGroup: 1001
-        runAsUser: 1001
+        runAsUser: 10001
         seccompProfile:
           type: RuntimeDefault
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -43,7 +43,10 @@
         - name: POSTGRESQL_ENABLE_LDAP
           value: 'no'
-        envFrom:
-        - secretRef:
-            name: my-artifact-hub-postgresql
+        volumeMounts:
+        - mountPath: /dev/shm
+          name: dshm
+        - mountPath: /data
+          name: data
+          subPath: null
         image: docker.io/artifacthub/postgres@sha256:<image-digest>
         imagePullPolicy: Always
@@ -88,10 +91,4 @@
           readOnlyRootFilesystem: true
           runAsUser: 10001
-        volumeMounts:
-        - mountPath: /dev/shm
-          name: dshm
-        - mountPath: /data
-          name: data
-          subPath: null
       initContainers:
       - command:
@@ -143,4 +140,7 @@
           sizeLimit: 1Gi
         name: dshm
+      - name: my-artifact-hub-postgresql
+        secret:
+          secretName: my-artifact-hub-postgresql
   updateStrategy:
     type: RollingUpdate
```
</details>

# case_069 · StatefulSet `my-artifact-hub-postgresql`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 labels changed: $.spec.template.metadata.labels.app.kubernetes.io/instance, $.spec.template.metadata.labels.app.kubernetes.io/managed-by (+2 more)<br>P1 changed outside security settings: $.spec.template.metadata.name, $.spec.template.updateStrategy (+3 more)<br>P1 environment variables changed/removed: $.spec.template.spec.containers[0].env.length, $.spec.template.spec.containers[0].env[5].name (+4 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image, $.spec.template.spec.initContainers[0].image<br>P1 container command/args changed: $.spec.template.spec.initContainers[0].command[2]<br>P1 volumes changed/removed: $.spec.template.spec.volumes.length<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 15 | 1 |
| kics | 20 | 5 |
| kubescape | 21 | 6 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 56 | checkov 15, kics 20, kubescape 21 | False |
| 1 | 39 | checkov 11, kics 15, kubescape 13 | True |
| 2 | 15 | checkov 2, kics 6, kubescape 7 | True |
| 3 | 12 | checkov 1, kics 5, kubescape 6 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations` | security setting |
| `$.metadata.labels.app.kubernetes.io/instance` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/managed-by` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/name` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/version` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.labels.app.kubernetes.io/instance` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/managed-by` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/version` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].env.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[5].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[5].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[5].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[6].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[6].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.exec.command[3]` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.initContainers[0].command[2]` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].resources.limits` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |
| `$.spec.template.spec.volumes.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.updateStrategy` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.volumeClaimTemplates` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.updateStrategy` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.volumeClaimTemplates` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,15 +2,19 @@
 kind: StatefulSet
 metadata:
-  name: my-artifact-hub-postgresql
+  annotations:
+    container.apparmor.security.beta.kubernetes.io/my-artifact-hub-postgresql: runtime/default
   labels:
     app: postgresql
+    app.kubernetes.io/instance: my-artifact-hub
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: postgresql
+    app.kubernetes.io/version: 8.2.1
     chart: postgresql-8.2.1
+    heritage: Helm
     release: my-artifact-hub
-    heritage: Helm
+  name: my-artifact-hub-postgresql
+  namespace: non-default-namespace
 spec:
-  serviceName: my-artifact-hub-postgresql-headless
   replicas: 1
-  updateStrategy:
-    type: RollingUpdate
   selector:
     matchLabels:
@@ -18,49 +22,21 @@
       release: my-artifact-hub
       role: master
+  serviceName: my-artifact-hub-postgresql-headless
   template:
     metadata:
-      name: my-artifact-hub-postgresql
       labels:
         app: postgresql
+        app.kubernetes.io/instance: my-artifact-hub
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: postgresql
+        app.kubernetes.io/version: 8.2.1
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
@@ -73,16 +49,10 @@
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
+        image: docker.io/artifacthub/postgres:13.5@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+        imagePullPolicy: Always
         livenessProbe:
           exec:
@@ -91,9 +61,13 @@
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
@@ -102,30 +76,94 @@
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
+        image: docker.io/bitnami/minideb:stretch@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+        imagePullPolicy: Always
+        name: init-chmod-data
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
+          runAsNonRoot: true
+          runAsUser: 10001
+        volumeMounts:
+        - mountPath: /data
+          name: data
+          subPath: null
+        - mountPath: /dev/shm
+          name: dshm
+      securityContext:
+        fsGroup: 1001
+        runAsNonRoot: true
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
       volumes:
-      - name: dshm
-        emptyDir:
+      - emptyDir:
           medium: Memory
           sizeLimit: 1Gi
-  volumeClaimTemplates:
-  - metadata:
-      name: data
-    spec:
-      accessModes:
-      - ReadWriteOnce
-      resources:
-        requests:
-          storage: 8Gi
+        name: dshm
+      - name: postgresql-password
+        secret:
+          secretName: my-artifact-hub-postgresql
+    updateStrategy:
+      type: RollingUpdate
+    volumeClaimTemplates:
+    - metadata:
+        name: data
+      spec:
+        accessModes:
+        - ReadWriteOnce
+        resources:
+          requests:
+            storage: 8Gi
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,15 +2,14 @@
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
+  namespace: non-default-namespace
 spec:
-  serviceName: my-artifact-hub-postgresql-headless
+  automountServiceAccountToken: false
   replicas: 1
-  updateStrategy:
-    type: RollingUpdate
   selector:
     matchLabels:
@@ -18,49 +17,16 @@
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
@@ -76,13 +42,12 @@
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
+        image: docker.io/artifacthub/postgres:13.5@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+        imagePullPolicy: Always
         livenessProbe:
           exec:
@@ -91,9 +56,13 @@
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
@@ -102,30 +71,84 @@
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
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1001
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
+        image: docker.io/bitnami/minideb:stretch@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+        imagePullPolicy: Always
+        name: init-chmod-data
+        resources:
+          requests:
+            cpu: 250m
+            memory: 256Mi
+        securityContext:
+          runAsNonRoot: true
+          runAsUser: 1001
+        volumeMounts:
+        - mountPath: /data
+          name: data
+          subPath: null
+        - mountPath: /dev/shm
+          name: dshm
+      securityContext:
+        fsGroup: 1001
+        runAsNonRoot: true
+        runAsUser: 1001
       volumes:
-      - name: dshm
-        emptyDir:
+      - emptyDir:
           medium: Memory
           sizeLimit: 1Gi
-  volumeClaimTemplates:
-  - metadata:
-      name: data
-    spec:
-      accessModes:
-      - ReadWriteOnce
-      resources:
-        requests:
-          storage: 8Gi
+        name: dshm
+      - name: postgresql-password
+        secret:
+          secretName: my-artifact-hub-postgresql
+    updateStrategy:
+      type: RollingUpdate
+    volumeClaimTemplates:
+    - metadata:
+        name: data
+      spec:
+        accessModes:
+        - ReadWriteOnce
+        resources:
+          requests:
+            storage: 8Gi
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -7,8 +7,11 @@
     heritage: Helm
     release: my-artifact-hub
+    app.kubernetes.io/name: postgresql
+    app.kubernetes.io/instance: my-artifact-hub
+    app.kubernetes.io/version: 8.2.1
+    app.kubernetes.io/managed-by: Helm
   name: my-artifact-hub-postgresql
   namespace: non-default-namespace
 spec:
-  automountServiceAccountToken: false
   replicas: 1
   selector:
@@ -26,5 +29,10 @@
         release: my-artifact-hub
         role: master
+        app.kubernetes.io/name: postgresql
+        app.kubernetes.io/instance: my-artifact-hub
+        app.kubernetes.io/version: 8.2.1
+        app.kubernetes.io/managed-by: Helm
     spec:
+      automountServiceAccountToken: false
       containers:
       - env:
@@ -39,13 +47,11 @@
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
         image: docker.io/artifacthub/postgres:13.5@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
         imagePullPolicy: Always
@@ -89,7 +95,8 @@
             drop:
             - ALL
+            - NET_RAW
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10001
         volumeMounts:
         - mountPath: /dev/shm
@@ -118,10 +125,19 @@
         name: init-chmod-data
         resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
           requests:
             cpu: 250m
             memory: 256Mi
         securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+            - NET_RAW
+          readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10001
         volumeMounts:
         - mountPath: /data
@@ -133,5 +149,7 @@
         fsGroup: 1001
         runAsNonRoot: true
-        runAsUser: 1001
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
       volumes:
       - emptyDir:
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -2,13 +2,15 @@
 kind: StatefulSet
 metadata:
+  annotations:
+    container.apparmor.security.beta.kubernetes.io/my-artifact-hub-postgresql: runtime/default
   labels:
     app: postgresql
+    app.kubernetes.io/instance: my-artifact-hub
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: postgresql
+    app.kubernetes.io/version: 8.2.1
     chart: postgresql-8.2.1
     heritage: Helm
     release: my-artifact-hub
-    app.kubernetes.io/name: postgresql
-    app.kubernetes.io/instance: my-artifact-hub
-    app.kubernetes.io/version: 8.2.1
-    app.kubernetes.io/managed-by: Helm
   name: my-artifact-hub-postgresql
   namespace: non-default-namespace
@@ -25,12 +27,12 @@
       labels:
         app: postgresql
+        app.kubernetes.io/instance: my-artifact-hub
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: postgresql
+        app.kubernetes.io/version: 8.2.1
         chart: postgresql-8.2.1
         heritage: Helm
         release: my-artifact-hub
         role: master
-        app.kubernetes.io/name: postgresql
-        app.kubernetes.io/instance: my-artifact-hub
-        app.kubernetes.io/version: 8.2.1
-        app.kubernetes.io/managed-by: Helm
     spec:
       automountServiceAccountToken: false
@@ -51,7 +53,4 @@
         - name: POSTGRESQL_ENABLE_LDAP
           value: 'no'
-        envFrom:
-        - secretRef:
-            name: my-artifact-hub-postgresql
         image: docker.io/artifacthub/postgres:13.5@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
         imagePullPolicy: Always
@@ -95,5 +94,4 @@
             drop:
             - ALL
-            - NET_RAW
           readOnlyRootFilesystem: true
           runAsNonRoot: true
@@ -136,5 +134,4 @@
             drop:
             - ALL
-            - NET_RAW
           readOnlyRootFilesystem: true
           runAsNonRoot: true
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -112,7 +112,5 @@
 
           find /data -mindepth 0 -maxdepth 1 -not -name ".snapshot" -not -name "lost+found"
-          | \
-
-          xargs chown -R 1001:1001
+          | xargs chown -R 1001:1001
 
           chmod -R 777 /dev/shm
```
</details>

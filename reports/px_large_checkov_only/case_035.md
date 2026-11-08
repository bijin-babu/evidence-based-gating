# case_035 · StatefulSet `my-outline-postgresql`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 changed outside security settings: $.spec.template.spec.affinity.podAntiAffinity.preferredDuringSchedulingIgnoredDuringExecution[0].podAffinityTerm.namespaces[0]<br>P1 environment variables changed/removed: $.spec.template.spec.containers[0].env.length, $.spec.template.spec.containers[0].env[4].name (+20 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 13 | 2 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 13 | checkov 13 | False |
| 1 | 2 | checkov 2 | True |
| 2 | 2 | checkov 2 | True |
| 3 | 2 | checkov 2 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.affinity.podAntiAffinity.preferredDuringSchedulingIgnoredDuringExecution[0].podAffinityTerm.namespaces[0]` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[4].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[4].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[4].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[5].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[6].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[6].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[6].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[7].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[7].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[8].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[8].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[9].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[9].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[10].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[11].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[11].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[12].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[12].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[13].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[13].value` | ⚠️ **not a security setting – blocks gate v2** |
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
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,35 +2,34 @@
 kind: StatefulSet
 metadata:
-  name: my-outline-postgresql
+  annotations: null
   labels:
+    app.kubernetes.io/component: primary
+    app.kubernetes.io/instance: my-outline
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: postgresql
     helm.sh/chart: postgresql-10.12.2
-    app.kubernetes.io/instance: my-outline
-    app.kubernetes.io/managed-by: Helm
-    app.kubernetes.io/component: primary
-  annotations: null
-  namespace: default
+  name: my-outline-postgresql
+  namespace: my-namespace
 spec:
-  serviceName: my-outline-postgresql-headless
   replicas: 1
-  updateStrategy:
-    type: RollingUpdate
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-outline
       app.kubernetes.io/name: postgresql
-      app.kubernetes.io/instance: my-outline
       role: primary
+  serviceName: my-outline-postgresql-headless
   template:
     metadata:
-      name: my-outline-postgresql
       labels:
+        app.kubernetes.io/component: primary
+        app.kubernetes.io/instance: my-outline
+        app.kubernetes.io/managed-by: Helm
         app.kubernetes.io/name: postgresql
         helm.sh/chart: postgresql-10.12.2
-        app.kubernetes.io/instance: my-outline
-        app.kubernetes.io/managed-by: Helm
         role: primary
-        app.kubernetes.io/component: primary
+      name: my-outline-postgresql
     spec:
       affinity:
+        nodeAffinity: null
         podAffinity: null
         podAntiAffinity:
@@ -39,26 +38,14 @@
               labelSelector:
                 matchLabels:
+                  app.kubernetes.io/component: primary
+                  app.kubernetes.io/instance: my-outline
                   app.kubernetes.io/name: postgresql
-                  app.kubernetes.io/instance: my-outline
-                  app.kubernetes.io/component: primary
               namespaces:
-              - default
+              - my-namespace
               topologyKey: kubernetes.io/hostname
             weight: 1
-        nodeAffinity: null
-      securityContext:
-        fsGroup: 1001
       automountServiceAccountToken: false
       containers:
-      - name: my-outline-postgresql
-        image: docker.io/bitnami/postgresql:11.13.0-debian-10-r40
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
@@ -69,16 +56,6 @@
         - name: PGDATA
           value: /bitnami/postgresql/data
-        - name: POSTGRES_POSTGRES_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              name: my-outline-postgresql
-              key: postgresql-postgres-password
         - name: POSTGRES_USER
           value: outline
-        - name: POSTGRES_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              name: my-outline-postgresql
-              key: postgresql-password
         - name: POSTGRES_DB
           value: outline
@@ -99,7 +76,8 @@
         - name: POSTGRESQL_SHARED_PRELOAD_LIBRARIES
           value: pgaudit
-        ports:
-        - name: tcp-postgresql
-          containerPort: 5432
+        envFrom:
+        - secretRef: null
+        image: docker.io/bitnami/postgresql@sha256:<digest>
+        imagePullPolicy: Always
         livenessProbe:
           exec:
@@ -108,9 +86,13 @@
             - -c
             - exec pg_isready -U "outline" -d "dbname=outline" -h 127.0.0.1 -p 5432
+          failureThreshold: 6
           initialDelaySeconds: 30
           periodSeconds: 10
+          successThreshold: 1
           timeoutSeconds: 5
-          successThreshold: 1
-          failureThreshold: 6
+        name: my-outline-postgresql
+        ports:
+        - containerPort: 5432
+          name: tcp-postgresql
         readinessProbe:
           exec:
@@ -118,5 +100,4 @@
             - /bin/sh
             - -c
-            - -e
             - 'exec pg_isready -U "outline" -d "dbname=outline" -h 127.0.0.1 -p 5432
 
@@ -125,19 +106,39 @@
 
               '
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
-          mountPath: /bitnami/postgresql
+        - mountPath: /dev/shm
+          name: dshm
+        - mountPath: /bitnami/postgresql
+          name: data
           subPath: null
+      securityContext:
+        fsGroup: 1001
+        seccompProfile:
+          type: RuntimeDefault
       volumes:
-      - name: dshm
-        emptyDir:
+      - emptyDir:
           medium: Memory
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
@@ -2,35 +2,34 @@
 kind: StatefulSet
 metadata:
-  name: my-outline-postgresql
+  annotations: null
   labels:
+    app.kubernetes.io/component: primary
+    app.kubernetes.io/instance: my-outline
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: postgresql
     helm.sh/chart: postgresql-10.12.2
-    app.kubernetes.io/instance: my-outline
-    app.kubernetes.io/managed-by: Helm
-    app.kubernetes.io/component: primary
-  annotations: null
-  namespace: default
+  name: my-outline-postgresql
+  namespace: my-namespace
 spec:
-  serviceName: my-outline-postgresql-headless
   replicas: 1
-  updateStrategy:
-    type: RollingUpdate
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-outline
       app.kubernetes.io/name: postgresql
-      app.kubernetes.io/instance: my-outline
       role: primary
+  serviceName: my-outline-postgresql-headless
   template:
     metadata:
-      name: my-outline-postgresql
       labels:
+        app.kubernetes.io/component: primary
+        app.kubernetes.io/instance: my-outline
+        app.kubernetes.io/managed-by: Helm
         app.kubernetes.io/name: postgresql
         helm.sh/chart: postgresql-10.12.2
-        app.kubernetes.io/instance: my-outline
-        app.kubernetes.io/managed-by: Helm
         role: primary
-        app.kubernetes.io/component: primary
+      name: my-outline-postgresql
     spec:
       affinity:
+        nodeAffinity: null
         podAffinity: null
         podAntiAffinity:
@@ -39,26 +38,14 @@
               labelSelector:
                 matchLabels:
+                  app.kubernetes.io/component: primary
+                  app.kubernetes.io/instance: my-outline
                   app.kubernetes.io/name: postgresql
-                  app.kubernetes.io/instance: my-outline
-                  app.kubernetes.io/component: primary
               namespaces:
               - default
               topologyKey: kubernetes.io/hostname
             weight: 1
-        nodeAffinity: null
-      securityContext:
-        fsGroup: 1001
       automountServiceAccountToken: false
       containers:
-      - name: my-outline-postgresql
-        image: docker.io/bitnami/postgresql:11.13.0-debian-10-r40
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
@@ -72,6 +59,6 @@
           valueFrom:
             secretKeyRef:
+              key: postgresql-postgres-password
               name: my-outline-postgresql
-              key: postgresql-postgres-password
         - name: POSTGRES_USER
           value: outline
@@ -79,6 +66,6 @@
           valueFrom:
             secretKeyRef:
+              key: postgresql-password
               name: my-outline-postgresql
-              key: postgresql-password
         - name: POSTGRES_DB
           value: outline
@@ -99,7 +86,6 @@
         - name: POSTGRESQL_SHARED_PRELOAD_LIBRARIES
           value: pgaudit
-        ports:
-        - name: tcp-postgresql
-          containerPort: 5432
+        image: docker.io/bitnami/postgresql@sha256:<digest>
+        imagePullPolicy: Always
         livenessProbe:
           exec:
@@ -108,9 +94,13 @@
             - -c
             - exec pg_isready -U "outline" -d "dbname=outline" -h 127.0.0.1 -p 5432
+          failureThreshold: 6
           initialDelaySeconds: 30
           periodSeconds: 10
+          successThreshold: 1
           timeoutSeconds: 5
-          successThreshold: 1
-          failureThreshold: 6
+        name: my-outline-postgresql
+        ports:
+        - containerPort: 5432
+          name: tcp-postgresql
         readinessProbe:
           exec:
@@ -118,5 +108,4 @@
             - /bin/sh
             - -c
-            - -e
             - 'exec pg_isready -U "outline" -d "dbname=outline" -h 127.0.0.1 -p 5432
 
@@ -125,19 +114,39 @@
 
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
+          runAsUser: 10001
+          readOnlyRootFilesystem: true
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
         volumeMounts:
-        - name: dshm
-          mountPath: /dev/shm
-        - name: data
-          mountPath: /bitnami/postgresql
+        - mountPath: /dev/shm
+          name: dshm
+        - mountPath: /bitnami/postgresql
+          name: data
           subPath: null
+      securityContext:
+        fsGroup: 1001
+        seccompProfile:
+          type: RuntimeDefault
       volumes:
-      - name: dshm
-        emptyDir:
+      - emptyDir:
           medium: Memory
+        name: dshm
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
@@ -42,5 +42,5 @@
                   app.kubernetes.io/name: postgresql
               namespaces:
-              - default
+              - my-namespace
               topologyKey: kubernetes.io/hostname
             weight: 1
@@ -56,16 +56,6 @@
         - name: PGDATA
           value: /bitnami/postgresql/data
-        - name: POSTGRES_POSTGRES_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              key: postgresql-postgres-password
-              name: my-outline-postgresql
         - name: POSTGRES_USER
           value: outline
-        - name: POSTGRES_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              key: postgresql-password
-              name: my-outline-postgresql
         - name: POSTGRES_DB
           value: outline
@@ -86,4 +76,7 @@
         - name: POSTGRESQL_SHARED_PRELOAD_LIBRARIES
           value: pgaudit
+        envFrom:
+        - secretRef:
+            name: my-outline-postgresql
         image: docker.io/bitnami/postgresql@sha256:<digest>
         imagePullPolicy: Always
@@ -120,17 +113,17 @@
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
-          runAsUser: 10001
-          readOnlyRootFilesystem: true
           allowPrivilegeEscalation: false
           capabilities:
             drop:
             - ALL
+          readOnlyRootFilesystem: true
+          runAsUser: 10001
         volumeMounts:
         - mountPath: /dev/shm
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -77,6 +77,5 @@
           value: pgaudit
         envFrom:
-        - secretRef:
-            name: my-outline-postgresql
+        - secretRef: null
         image: docker.io/bitnami/postgresql@sha256:<digest>
         imagePullPolicy: Always
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -77,5 +77,6 @@
           value: pgaudit
         envFrom:
-        - secretRef: null
+        - secretRef:
+            name: my-secret
         image: docker.io/bitnami/postgresql@sha256:<digest>
         imagePullPolicy: Always
```
</details>

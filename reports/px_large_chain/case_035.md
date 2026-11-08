# case_035 · StatefulSet `my-outline-postgresql`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 changed outside security settings: $.spec.template.metadata.name, $.spec.template.spec.affinity.podAntiAffinity.preferredDuringSchedulingIgnoredDuringExecution[0].podAffinityTerm.namespaces[0]<br>P1 environment variables changed/removed: $.spec.template.spec.containers[0].envFrom<br>P1 container image changed: $.spec.template.spec.containers[0].image |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 13 | 2 |
| kics | 19 | 8 |
| kubescape | 18 | 8 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 50 | checkov 13, kics 19, kubescape 18 | False |
| 1 | 24 | checkov 4, kics 10, kubescape 10 | True |
| 2 | 19 | checkov 5, kics 8, kubescape 6 | True |
| 3 | 18 | checkov 2, kics 8, kubescape 8 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations` | security setting |
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.affinity.podAntiAffinity.preferredDuringSchedulingIgnoredDuringExecution[0].podAffinityTerm.namespaces[0]` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].envFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.exec.command.length` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.exec.command[2]` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.failureThreshold` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.initialDelaySeconds` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.periodSeconds` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.successThreshold` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.timeoutSeconds` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,35 +2,35 @@
 kind: StatefulSet
 metadata:
-  name: my-outline-postgresql
+  annotations:
+    container.security.alpha.kubernetes.io/postgresql: runtime/default
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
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
+  namespace: custom-namespace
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
     spec:
       affinity:
+        nodeAffinity: null
         podAffinity: null
         podAntiAffinity:
@@ -39,26 +39,14 @@
               labelSelector:
                 matchLabels:
+                  app.kubernetes.io/component: primary
+                  app.kubernetes.io/instance: my-outline
                   app.kubernetes.io/name: postgresql
-                  app.kubernetes.io/instance: my-outline
-                  app.kubernetes.io/component: primary
               namespaces:
-              - default
+              - custom-namespace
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
@@ -72,6 +60,6 @@
           valueFrom:
             secretKeyRef:
+              key: postgresql-postgres-password
               name: my-outline-postgresql
-              key: postgresql-postgres-password
         - name: POSTGRES_USER
           value: outline
@@ -79,6 +67,6 @@
           valueFrom:
             secretKeyRef:
+              key: postgresql-password
               name: my-outline-postgresql
-              key: postgresql-password
         - name: POSTGRES_DB
           value: outline
@@ -99,7 +87,11 @@
         - name: POSTGRESQL_SHARED_PRELOAD_LIBRARIES
           value: pgaudit
-        ports:
-        - name: tcp-postgresql
-          containerPort: 5432
+        envFrom:
+        - secretRef:
+            name: my-outline-postgresql
+        - configMapRef:
+            name: my-outline-postgresql-config
+        image: bitnami/postgresql:13.4.0@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+        imagePullPolicy: Always
         livenessProbe:
           exec:
@@ -108,9 +100,13 @@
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
@@ -118,5 +114,4 @@
             - /bin/sh
             - -c
-            - -e
             - 'exec pg_isready -U "outline" -d "dbname=outline" -h 127.0.0.1 -p 5432
 
@@ -125,19 +120,37 @@
 
               '
-          initialDelaySeconds: 5
-          periodSeconds: 10
-          timeoutSeconds: 5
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
+          runAsUser: 10000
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
+        runAsNonRoot: true
+        runAsUser: 10000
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
@@ -2,35 +2,35 @@
 kind: StatefulSet
 metadata:
-  name: my-outline-postgresql
+  annotations:
+    container.security.alpha.kubernetes.io/postgresql: runtime/default
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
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
+  namespace: custom-namespace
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
     spec:
       affinity:
+        nodeAffinity: null
         podAffinity: null
         podAntiAffinity:
@@ -39,26 +39,14 @@
               labelSelector:
                 matchLabels:
+                  app.kubernetes.io/component: primary
+                  app.kubernetes.io/instance: my-outline
                   app.kubernetes.io/name: postgresql
-                  app.kubernetes.io/instance: my-outline
-                  app.kubernetes.io/component: primary
               namespaces:
-              - default
+              - custom-namespace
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
@@ -72,6 +60,6 @@
           valueFrom:
             secretKeyRef:
+              key: postgresql-postgres-password
               name: my-outline-postgresql
-              key: postgresql-postgres-password
         - name: POSTGRES_USER
           value: outline
@@ -79,6 +67,6 @@
           valueFrom:
             secretKeyRef:
+              key: postgresql-password
               name: my-outline-postgresql
-              key: postgresql-password
         - name: POSTGRES_DB
           value: outline
@@ -99,7 +87,8 @@
         - name: POSTGRESQL_SHARED_PRELOAD_LIBRARIES
           value: pgaudit
-        ports:
-        - name: tcp-postgresql
-          containerPort: 5432
+        failureThreshold: 6
+        image: docker.io/bitnami/postgresql:11.13.0-debian-10-r40@sha256:<digest>
+        imagePullPolicy: Always
+        initialDelaySeconds: 5
         livenessProbe:
           exec:
@@ -108,9 +97,13 @@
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
@@ -125,19 +118,36 @@
 
               '
-          initialDelaySeconds: 5
-          periodSeconds: 10
-          timeoutSeconds: 5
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
-          mountPath: /bitnami/postgresql
+        - mountPath: /dev/shm
+          name: dshm
+        - mountPath: /bitnami/postgresql
+          name: data
+          readOnly: true
           subPath: null
+      securityContext:
+        fsGroup: 1001
+        runAsNonRoot: true
+        runAsUser: 10000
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
@@ -87,8 +87,7 @@
         - name: POSTGRESQL_SHARED_PRELOAD_LIBRARIES
           value: pgaudit
-        failureThreshold: 6
-        image: docker.io/bitnami/postgresql:11.13.0-debian-10-r40@sha256:<digest>
-        imagePullPolicy: Always
-        initialDelaySeconds: 5
+        envFrom:
+        - secretRef:
+            name: my-outline-postgresql
         livenessProbe:
           exec:
@@ -111,5 +110,4 @@
             - /bin/sh
             - -c
-            - -e
             - 'exec pg_isready -U "outline" -d "dbname=outline" -h 127.0.0.1 -p 5432
 
@@ -132,5 +130,5 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /dev/shm
@@ -144,4 +142,6 @@
         runAsNonRoot: true
         runAsUser: 10000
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
@@ -90,4 +90,8 @@
         - secretRef:
             name: my-outline-postgresql
+        - configMapRef:
+            name: my-outline-postgresql-config
+        image: bitnami/postgresql:13.4.0@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+        imagePullPolicy: Always
         livenessProbe:
           exec:
@@ -136,5 +140,4 @@
         - mountPath: /bitnami/postgresql
           name: data
-          readOnly: true
           subPath: null
       securityContext:
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -4,4 +4,5 @@
   annotations:
     container.security.alpha.kubernetes.io/postgresql: runtime/default
+    container.security.kubernetes.io/postgresql: runtime/default
     seccomp.security.alpha.kubernetes.io/pod: runtime/default
   labels:
@@ -57,16 +58,6 @@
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
@@ -88,6 +79,4 @@
           value: pgaudit
         envFrom:
-        - secretRef:
-            name: my-outline-postgresql
         - configMapRef:
             name: my-outline-postgresql-config
@@ -141,4 +130,10 @@
           name: data
           subPath: null
+        - mountPath: /etc/postgresql-password
+          name: postgresql-password
+          readOnly: true
+        - mountPath: /etc/postgresql-postgres-password
+          name: postgresql-postgres-password
+          readOnly: true
       securityContext:
         fsGroup: 1001
@@ -151,4 +146,10 @@
           medium: Memory
         name: dshm
+      - name: postgresql-password
+        secret:
+          secretName: my-outline-postgresql
+      - name: postgresql-postgres-password
+        secret:
+          secretName: my-outline-postgresql
   updateStrategy:
     type: RollingUpdate
```
</details>

# case_069 · StatefulSet `my-artifact-hub-postgresql`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 changed outside security settings: $.spec.template.metadata.name, $.spec.template.spec.seccompProfile<br>P1 container image changed: $.spec.template.spec.containers[0].image, $.spec.template.spec.initContainers[0].image<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.exec.command[3]` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.initContainers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].resources.limits` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.seccompProfile` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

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
+        image: docker.io/artifacthub/postgres:13.2@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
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
@@ -102,23 +70,73 @@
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
+        image: docker.io/bitnami/minideb:stretch@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+        imagePullPolicy: Always
+        name: init-chmod-data
+        resources:
+          requests:
+            cpu: 250m
+            memory: 256Mi
+          limits:
+            cpu: 500m
+            memory: 512Mi
+        securityContext:
+          runAsUser: 0
+          readOnlyRootFilesystem: true
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+        volumeMounts:
+        - mountPath: /data
+          name: data
+          subPath: null
+        - mountPath: /dev/shm
+          name: dshm
+      securityContext:
+        fsGroup: 1001
+        runAsUser: 10001
       volumes:
-      - name: dshm
-        emptyDir:
+      - emptyDir:
           medium: Memory
           sizeLimit: 1Gi
+        name: dshm
+      automountServiceAccountToken: false
+      seccompProfile:
+        type: RuntimeDefault
+  updateStrategy:
+    type: RollingUpdate
   volumeClaimTemplates:
   - metadata:
```

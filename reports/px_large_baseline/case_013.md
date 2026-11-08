# case_013 · StatefulSet `my-keycloak-postgresql`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |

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
+  namespace: my-custom-namespace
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
+        image: docker.io/bitnami/postgresql@sha256:<IMAGE_DIGEST>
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

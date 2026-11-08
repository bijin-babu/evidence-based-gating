# case_035 · StatefulSet `my-outline-postgresql`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 changed outside security settings: $.spec.template.spec.affinity.podAntiAffinity.preferredDuringSchedulingIgnoredDuringExecution[0].podAffinityTerm.namespaces[0]<br>P1 container image changed: $.spec.template.spec.containers[0].image |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations` | security setting |
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.affinity.podAntiAffinity.preferredDuringSchedulingIgnoredDuringExecution[0].podAffinityTerm.namespaces[0]` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,35 +2,35 @@
 kind: StatefulSet
 metadata:
-  name: my-outline-postgresql
+  annotations:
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
+      name: my-outline-postgresql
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
@@ -99,7 +87,6 @@
         - name: POSTGRESQL_SHARED_PRELOAD_LIBRARIES
           value: pgaudit
-        ports:
-        - name: tcp-postgresql
-          containerPort: 5432
+        image: docker.io/bitnami/postgresql:11.13.0-debian-10-r40@sha256:<digest>
+        imagePullPolicy: Always
         livenessProbe:
           exec:
@@ -108,9 +95,13 @@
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
@@ -125,19 +116,38 @@
 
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

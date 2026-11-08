# case_137 · StatefulSet `my-nacos-mysql-secondary`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 changed outside security settings: $.spec.podManagementPolicy<br>P1 container image changed: $.spec.template.spec.containers[0].image |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.podManagementPolicy` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.cpu` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.memory` | security setting |
| `$.spec.template.spec.containers[0].resources.requests.cpu` | security setting |
| `$.spec.template.spec.containers[0].resources.requests.memory` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,38 +2,37 @@
 kind: StatefulSet
 metadata:
-  name: my-nacos-mysql-secondary
-  namespace: default
   labels:
-    app.kubernetes.io/name: mysql
-    helm.sh/chart: mysql-9.5.0
+    app.kubernetes.io/component: secondary
     app.kubernetes.io/instance: my-nacos
     app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: mysql
     app.kubernetes.io/version: 8.0.32
-    app.kubernetes.io/component: secondary
+    helm.sh/chart: mysql-9.5.0
+  name: my-nacos-mysql-secondary
+  namespace: my-custom-namespace
 spec:
+  podManagementPolicy: OrderedReady
   replicas: 1
-  podManagementPolicy: ''
   selector:
     matchLabels:
+      app.kubernetes.io/component: secondary
+      app.kubernetes.io/instance: my-nacos
       app.kubernetes.io/name: mysql
-      app.kubernetes.io/instance: my-nacos
-      app.kubernetes.io/component: secondary
   serviceName: my-nacos-mysql-secondary
-  updateStrategy:
-    type: RollingUpdate
   template:
     metadata:
       annotations:
         checksum/configuration: af1b7274dd944d53e02f55bf9520343698ecd7c79a9525c72e059c35a0078f2a
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
-        app.kubernetes.io/name: mysql
-        helm.sh/chart: mysql-9.5.0
+        app.kubernetes.io/component: secondary
         app.kubernetes.io/instance: my-nacos
         app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: mysql
         app.kubernetes.io/version: 8.0.32
-        app.kubernetes.io/component: secondary
+        helm.sh/chart: mysql-9.5.0
     spec:
-      serviceAccountName: my-nacos-mysql
       affinity:
+        nodeAffinity: null
         podAffinity: null
         podAntiAffinity:
@@ -46,17 +45,6 @@
               topologyKey: kubernetes.io/hostname
             weight: 1
-        nodeAffinity: null
-      securityContext:
-        fsGroup: 1001
-      initContainers: null
       containers:
-      - name: mysql
-        image: docker.io/bitnami/mysql:8.0.32-debian-11-r8
-        imagePullPolicy: IfNotPresent
-        securityContext:
-          allowPrivilegeEscalation: false
-          runAsNonRoot: true
-          runAsUser: 1001
-        env:
+      - env:
         - name: BITNAMI_DEBUG
           value: 'false'
@@ -74,23 +62,17 @@
           valueFrom:
             secretKeyRef:
+              key: mysql-root-password
               name: my-nacos-mysql
-              key: mysql-root-password
         - name: MYSQL_REPLICATION_PASSWORD
           valueFrom:
             secretKeyRef:
+              key: mysql-replication-password
               name: my-nacos-mysql
-              key: mysql-replication-password
         - name: TZ
           value: Asia/Shanghai
         envFrom: null
-        ports:
-        - name: mysql
-          containerPort: 3306
+        image: docker.io/bitnami/mysql:8.0.32-debian-11-r8@sha256:<image-digest>
+        imagePullPolicy: Always
         livenessProbe:
-          failureThreshold: 3
-          initialDelaySeconds: 5
-          periodSeconds: 10
-          successThreshold: 1
-          timeoutSeconds: 1
           exec:
             command:
@@ -100,5 +82,4 @@
               \ ]]; then\n    password_aux=$(cat \"$MYSQL_MASTER_ROOT_PASSWORD_FILE\"\
               )\nfi\nmysqladmin status -uroot -p\"${password_aux}\"\n"
-        readinessProbe:
           failureThreshold: 3
           initialDelaySeconds: 5
@@ -106,4 +87,9 @@
           successThreshold: 1
           timeoutSeconds: 1
+        name: mysql
+        ports:
+        - containerPort: 3306
+          name: mysql
+        readinessProbe:
           exec:
             command:
@@ -113,10 +99,25 @@
               \ ]]; then\n    password_aux=$(cat \"$MYSQL_MASTER_ROOT_PASSWORD_FILE\"\
               )\nfi\nmysqladmin status -uroot -p\"${password_aux}\"\n"
-        startupProbe:
-          failureThreshold: 15
-          initialDelaySeconds: 15
+          failureThreshold: 3
+          initialDelaySeconds: 5
           periodSeconds: 10
           successThreshold: 1
           timeoutSeconds: 1
+        resources:
+          limits:
+            cpu: 500m
+            memory: 1Gi
+          requests:
+            cpu: 250m
+            memory: 512Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          runAsNonRoot: true
+          runAsUser: 1001
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+        startupProbe:
           exec:
             command:
@@ -126,17 +127,27 @@
               \ ]]; then\n    password_aux=$(cat \"$MYSQL_MASTER_ROOT_PASSWORD_FILE\"\
               )\nfi\nmysqladmin status -uroot -p\"${password_aux}\"\n"
-        resources:
-          limits: {}
-          requests: {}
+          failureThreshold: 15
+          initialDelaySeconds: 15
+          periodSeconds: 10
+          successThreshold: 1
+          timeoutSeconds: 1
         volumeMounts:
-        - name: data
-          mountPath: /bitnami/mysql
-        - name: config
-          mountPath: /opt/bitnami/mysql/conf/my.cnf
+        - mountPath: /bitnami/mysql
+          name: data
+        - mountPath: /opt/bitnami/mysql/conf/my.cnf
+          name: config
           subPath: my.cnf
+      initContainers: null
+      securityContext:
+        fsGroup: 1001
+        runAsUser: 10001
+      serviceAccountName: my-nacos-mysql
+      automountServiceAccountToken: false
       volumes:
-      - name: config
-        configMap:
+      - configMap:
           name: my-nacos-mysql-secondary
-      - name: data
-        emptyDir: {}
+        name: config
+      - emptyDir: {}
+        name: data
+  updateStrategy:
+    type: RollingUpdate
```

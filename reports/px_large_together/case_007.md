# case_007 · Deployment `my-airflow-webserver`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image, $.spec.template.spec.initContainers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts.length, $.spec.template.spec.containers[0].volumeMounts[0].mountPath (+9 more)<br>P1 volumes changed/removed: $.spec.template.spec.volumes.length<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 10 | 2 |
| kics | 15 | 6 |
| kubescape | 22 | 9 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 47 | checkov 10, kics 15, kubescape 22 | False |
| 1 | 17 | checkov 2, kics 6, kubescape 9 | True |
| 2 | 17 | checkov 2, kics 6, kubescape 9 | True |
| 3 | 17 | checkov 2, kics 6, kubescape 9 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].volumeMounts[0].mountPath` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].volumeMounts[0].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].volumeMounts[0].subPath` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].volumeMounts[1].mountPath` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].volumeMounts[1].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].volumeMounts[1].subPath` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].volumeMounts[2].mountPath` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].volumeMounts[2].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].volumeMounts[2].subPath` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[0].resources.limits` | security setting |
| `$.spec.template.spec.initContainers[0].resources.requests` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.initContainers[0].volumeMounts.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |
| `$.spec.template.spec.volumes.length` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,40 +2,40 @@
 kind: Deployment
 metadata:
+  labels:
+    chart: airflow-1.15.0
+    component: webserver
+    heritage: Helm
+    release: my-airflow
+    tier: airflow
   name: my-airflow-webserver
-  labels:
-    tier: airflow
-    component: webserver
-    release: my-airflow
-    chart: airflow-1.15.0
-    heritage: Helm
+  namespace: my-namespace
 spec:
   replicas: 1
+  selector:
+    matchLabels:
+      component: webserver
+      release: my-airflow
+      tier: airflow
   strategy:
-    type: RollingUpdate
     rollingUpdate:
       maxSurge: 1
       maxUnavailable: 0
-  selector:
-    matchLabels:
-      tier: airflow
-      component: webserver
-      release: my-airflow
+    type: RollingUpdate
   template:
     metadata:
+      annotations:
+        checksum/airflow-config: 1cfe922755cd81d772245845a2f75d88c040d1a31c975675ebf9231a409c8dde
+        checksum/extra-configmaps: e862ea47e13e634cf17d476323784fa27dac20015550c230953b526182f5cac8
+        checksum/extra-secrets: e9582fdd622296c976cbc10a5ba7d6702c28a24fe80795ea5b84ba443a56c827
+        checksum/metadata-secret: 2f90abfdbbda02a225260292d7fb1faa8b9f07e6ff577633ad4b146b597ebb5d
+        checksum/pgbouncer-config-secret: 1dae2adc757473469686d37449d076b0c82404f61413b58ae68b3c5e99527688
+        checksum/webserver-config: 2f3fdfd294a37094d2abee43b2b09888a5c195ee03414996bf99a4681658af94
+        checksum/webserver-secret-key: 8029791237fe9d626d3f3534774fbdca17116f77d618245186c8282103e7c2bc
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
-        tier: airflow
         component: webserver
         release: my-airflow
-      annotations:
-        checksum/metadata-secret: 2f90abfdbbda02a225260292d7fb1faa8b9f07e6ff577633ad4b146b597ebb5d
-        checksum/pgbouncer-config-secret: 1dae2adc757473469686d37449d076b0c82404f61413b58ae68b3c5e99527688
-        checksum/webserver-secret-key: 8029791237fe9d626d3f3534774fbdca17116f77d618245186c8282103e7c2bc
-        checksum/airflow-config: 1cfe922755cd81d772245845a2f75d88c040d1a31c975675ebf9231a409c8dde
-        checksum/webserver-config: 2f3fdfd294a37094d2abee43b2b09888a5c195ee03414996bf99a4681658af94
-        checksum/extra-configmaps: e862ea47e13e634cf17d476323784fa27dac20015550c230953b526182f5cac8
-        checksum/extra-secrets: e9582fdd622296c976cbc10a5ba7d6702c28a24fe80795ea5b84ba443a56c827
+        tier: airflow
     spec:
-      serviceAccountName: my-airflow-webserver
-      nodeSelector: {}
       affinity:
         podAntiAffinity:
@@ -47,15 +47,104 @@
               topologyKey: kubernetes.io/hostname
             weight: 100
-      tolerations: []
-      topologySpreadConstraints: []
-      restartPolicy: Always
-      securityContext:
-        runAsUser: 50000
-        fsGroup: 0
-      initContainers:
-      - name: wait-for-airflow-migrations
-        resources: {}
-        image: apache/airflow:2.9.3
-        imagePullPolicy: IfNotPresent
+      automountServiceAccountToken: false
+      containers:
+      - args:
+        - bash
+        - -c
+        - exec airflow webserver
+        env:
+        - name: AIRFLOW__CORE__FERNET_KEY
+          valueFrom:
+            secretKeyRef:
+              key: fernet-key
+              name: my-airflow-fernet-key
+        - name: AIRFLOW_HOME
+          value: /opt/airflow
+        - name: AIRFLOW__CORE__SQL_ALCHEMY_CONN
+          valueFrom:
+            secretKeyRef:
+              key: connection
+              name: my-airflow-metadata
+        - name: AIRFLOW__DATABASE__SQL_ALCHEMY_CONN
+          valueFrom:
+            secretKeyRef:
+              key: connection
+              name: my-airflow-metadata
+        - name: AIRFLOW_CONN_AIRFLOW_DB
+          valueFrom:
+            secretKeyRef:
+              key: connection
+              name: my-airflow-metadata
+        - name: AIRFLOW__WEBSERVER__SECRET_KEY
+          valueFrom:
+            secretKeyRef:
+              key: webserver-secret-key
+              name: my-airflow-webserver-secret-key
+        - name: AIRFLOW__CELERY__BROKER_URL
+          valueFrom:
+            secretKeyRef:
+              key: connection
+              name: my-airflow-broker-url
+        envFrom: []
+        volumeMounts:
+        - mountPath: /opt/airflow/fernet-key
+          name: fernet-key-volume
+          readOnly: true
+          subPath: fernet-key
+        - mountPath: /opt/airflow/metadata-connection
+          name: metadata-connection-volume
+          readOnly: true
+          subPath: connection
+        - mountPath: /opt/airflow/broker-url-connection
+          name: broker-url-connection-volume
+          readOnly: true
+          subPath: connection
+        - mountPath: /opt/airflow/webserver-secret-key
+          name: webserver-secret-key-volume
+          readOnly: true
+          subPath: webserver-secret-key
+        - mountPath: /opt/airflow/pod_templates/pod_template_file.yaml
+          name: config
+          readOnly: true
+          subPath: pod_template_file.yaml
+        - mountPath: /opt/airflow/airflow.cfg
+          name: config
+          readOnly: true
+          subPath: airflow.cfg
+        - mountPath: /opt/airflow/config/airflow_local_settings.py
+          name: config
+          readOnly: true
+          subPath: airflow_local_settings.py
+        image: apache/airflow@sha256:<image-digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          failureThreshold: 5
+          httpGet:
+            path: /health
+            port: 8080
+            scheme: HTTP
+          initialDelaySeconds: 15
+          periodSeconds: 10
+          timeoutSeconds: 5
+        name: webserver
+        ports:
+        - containerPort: 8080
+          name: airflow-ui
+        readinessProbe:
+          failureThreshold: 5
+          httpGet:
+            path: /health
+            port: 8080
+            scheme: HTTP
+          initialDelaySeconds: 15
+          periodSeconds: 10
+          timeoutSeconds: 5
+        resources:
+          limits:
+            cpu: 500m
+            memory: 1Gi
+          requests:
+            cpu: 200m
+            memory: 512Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -63,25 +152,25 @@
             drop:
             - ALL
-        volumeMounts:
-        - name: config
-          mountPath: /opt/airflow/airflow.cfg
-          subPath: airflow.cfg
-          readOnly: true
-        - name: config
-          mountPath: /opt/airflow/config/airflow_local_settings.py
-          subPath: airflow_local_settings.py
-          readOnly: true
-        args:
+          readOnlyRootFilesystem: true
+        startupProbe:
+          failureThreshold: 6
+          httpGet:
+            path: /health
+            port: 8080
+            scheme: HTTP
+          periodSeconds: 10
+          timeoutSeconds: 20
+      initContainers:
+      - args:
         - airflow
         - db
         - check-migrations
         - --migration-wait-timeout=60
-        envFrom: []
         env:
         - name: AIRFLOW__CORE__FERNET_KEY
           valueFrom:
             secretKeyRef:
+              key: fernet-key
               name: my-airflow-fernet-key
-              key: fernet-key
         - name: AIRFLOW_HOME
           value: /opt/airflow
@@ -89,30 +178,37 @@
           valueFrom:
             secretKeyRef:
-              name: my-airflow-metadata
-              key: connection
+              key: connection
+              name: my-airflow-metadata
         - name: AIRFLOW__DATABASE__SQL_ALCHEMY_CONN
           valueFrom:
             secretKeyRef:
-              name: my-airflow-metadata
-              key: connection
+              key: connection
+              name: my-airflow-metadata
         - name: AIRFLOW_CONN_AIRFLOW_DB
           valueFrom:
             secretKeyRef:
-              name: my-airflow-metadata
-              key: connection
+              key: connection
+              name: my-airflow-metadata
         - name: AIRFLOW__WEBSERVER__SECRET_KEY
           valueFrom:
             secretKeyRef:
+              key: webserver-secret-key
               name: my-airflow-webserver-secret-key
-              key: webserver-secret-key
         - name: AIRFLOW__CELERY__BROKER_URL
           valueFrom:
             secretKeyRef:
+              key: connection
               name: my-airflow-broker-url
-              key: connection
-      containers:
-      - name: webserver
-        image: apache/airflow:2.9.3
-        imagePullPolicy: IfNotPresent
+        envFrom: []
+        image: apache/airflow@sha256:<image-digest>
+        imagePullPolicy: Always
+        name: wait-for-airflow-migrations
+        resources:
+          limits:
+            cpu: 500m
+            memory: 1Gi
+          requests:
+            cpu: 200m
+            memory: 512Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -120,87 +216,54 @@
             drop:
             - ALL
-        args:
-        - bash
-        - -c
-        - exec airflow webserver
-        resources: {}
+          readOnlyRootFilesystem: true
         volumeMounts:
-        - name: config
-          mountPath: /opt/airflow/pod_templates/pod_template_file.yaml
-          subPath: pod_template_file.yaml
-          readOnly: true
-        - name: config
-          mountPath: /opt/airflow/airflow.cfg
+        - mountPath: /opt/airflow/airflow.cfg
+          name: config
+          readOnly: true
           subPath: airflow.cfg
-          readOnly: true
-        - name: config
-          mountPath: /opt/airflow/config/airflow_local_settings.py
+        - mountPath: /opt/airflow/config/airflow_local_settings.py
+          name: config
+          readOnly: true
           subPath: airflow_local_settings.py
-          readOnly: true
-        ports:
-        - name: airflow-ui
-          containerPort: 8080
-        livenessProbe:
-          httpGet:
-            path: /health
-            port: 8080
-            scheme: HTTP
-          initialDelaySeconds: 15
-          timeoutSeconds: 5
-          failureThreshold: 5
-          periodSeconds: 10
-        readinessProbe:
-          httpGet:
-            path: /health
-            port: 8080
-            scheme: HTTP
-          initialDelaySeconds: 15
-          timeoutSeconds: 5
-          failureThreshold: 5
-          periodSeconds: 10
-        startupProbe:
-          httpGet:
-            path: /health
-            port: 8080
-            scheme: HTTP
-          timeoutSeconds: 20
-          failureThreshold: 6
-          periodSeconds: 10
-        envFrom: []
-        env:
-        - name: AIRFLOW__CORE__FERNET_KEY
-          valueFrom:
-            secretKeyRef:
-              name: my-airflow-fernet-key
-              key: fernet-key
-        - name: AIRFLOW_HOME
-          value: /opt/airflow
-        - name: AIRFLOW__CORE__SQL_ALCHEMY_CONN
-          valueFrom:
-            secretKeyRef:
-              name: my-airflow-metadata
-              key: connection
-        - name: AIRFLOW__DATABASE__SQL_ALCHEMY_CONN
-          valueFrom:
-            secretKeyRef:
-              name: my-airflow-metadata
-              key: connection
-        - name: AIRFLOW_CONN_AIRFLOW_DB
-          valueFrom:
-            secretKeyRef:
-              name: my-airflow-metadata
-              key: connection
-        - name: AIRFLOW__WEBSERVER__SECRET_KEY
-          valueFrom:
-            secretKeyRef:
-              name: my-airflow-webserver-secret-key
-              key: webserver-secret-key
-        - name: AIRFLOW__CELERY__BROKER_URL
-          valueFrom:
-            secretKeyRef:
-              name: my-airflow-broker-url
-              key: connection
+        - mountPath: /opt/airflow/fernet-key
+          name: fernet-key-volume
+          readOnly: true
+          subPath: fernet-key
+        - mountPath: /opt/airflow/metadata-connection
+          name: metadata-connection-volume
+          readOnly: true
+          subPath: connection
+        - mountPath: /opt/airflow/broker-url-connection
+          name: broker-url-connection-volume
+          readOnly: true
+          subPath: connection
+        - mountPath: /opt/airflow/webserver-secret-key
+          name: webserver-secret-key-volume
+          readOnly: true
+          subPath: webserver-secret-key
+      nodeSelector: {}
+      restartPolicy: Always
+      securityContext:
+        fsGroup: 0
+        runAsUser: 50000
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-airflow-webserver
+      tolerations: []
+      topologySpreadConstraints: []
       volumes:
-      - name: config
-        configMap:
+      - configMap:
           name: my-airflow-config
+        name: config
+      - name: fernet-key-volume
+        secret:
+          secretName: my-airflow-fernet-key
+      - name: metadata-connection-volume
+        secret:
+          secretName: my-airflow-metadata
+      - name: broker-url-connection-volume
+        secret:
+          secretName: my-airflow-broker-url
+      - name: webserver-secret-key-volume
+        secret:
+          secretName: my-airflow-webserver-secret-key
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,40 +2,40 @@
 kind: Deployment
 metadata:
+  labels:
+    chart: airflow-1.15.0
+    component: webserver
+    heritage: Helm
+    release: my-airflow
+    tier: airflow
   name: my-airflow-webserver
-  labels:
-    tier: airflow
-    component: webserver
-    release: my-airflow
-    chart: airflow-1.15.0
-    heritage: Helm
+  namespace: my-namespace
 spec:
   replicas: 1
+  selector:
+    matchLabels:
+      component: webserver
+      release: my-airflow
+      tier: airflow
   strategy:
-    type: RollingUpdate
     rollingUpdate:
       maxSurge: 1
       maxUnavailable: 0
-  selector:
-    matchLabels:
-      tier: airflow
-      component: webserver
-      release: my-airflow
+    type: RollingUpdate
   template:
     metadata:
+      annotations:
+        checksum/airflow-config: 1cfe922755cd81d772245845a2f75d88c040d1a31c975675ebf9231a409c8dde
+        checksum/extra-configmaps: e862ea47e13e634cf17d476323784fa27dac20015550c230953b526182f5cac8
+        checksum/extra-secrets: e9582fdd622296c976cbc10a5ba7d6702c28a24fe80795ea5b84ba443a56c827
+        checksum/metadata-secret: 2f90abfdbbda02a225260292d7fb1faa8b9f07e6ff577633ad4b146b597ebb5d
+        checksum/pgbouncer-config-secret: 1dae2adc757473469686d37449d076b0c82404f61413b58ae68b3c5e99527688
+        checksum/webserver-config: 2f3fdfd294a37094d2abee43b2b09888a5c195ee03414996bf99a4681658af94
+        checksum/webserver-secret-key: 8029791237fe9d626d3f3534774fbdca17116f77d618245186c8282103e7c2bc
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
-        tier: airflow
         component: webserver
         release: my-airflow
-      annotations:
-        checksum/metadata-secret: 2f90abfdbbda02a225260292d7fb1faa8b9f07e6ff577633ad4b146b597ebb5d
-        checksum/pgbouncer-config-secret: 1dae2adc757473469686d37449d076b0c82404f61413b58ae68b3c5e99527688
-        checksum/webserver-secret-key: 8029791237fe9d626d3f3534774fbdca17116f77d618245186c8282103e7c2bc
-        checksum/airflow-config: 1cfe922755cd81d772245845a2f75d88c040d1a31c975675ebf9231a409c8dde
-        checksum/webserver-config: 2f3fdfd294a37094d2abee43b2b09888a5c195ee03414996bf99a4681658af94
-        checksum/extra-configmaps: e862ea47e13e634cf17d476323784fa27dac20015550c230953b526182f5cac8
-        checksum/extra-secrets: e9582fdd622296c976cbc10a5ba7d6702c28a24fe80795ea5b84ba443a56c827
+        tier: airflow
     spec:
-      serviceAccountName: my-airflow-webserver
-      nodeSelector: {}
       affinity:
         podAntiAffinity:
@@ -47,15 +47,74 @@
               topologyKey: kubernetes.io/hostname
             weight: 100
-      tolerations: []
-      topologySpreadConstraints: []
-      restartPolicy: Always
-      securityContext:
-        runAsUser: 50000
-        fsGroup: 0
-      initContainers:
-      - name: wait-for-airflow-migrations
-        resources: {}
-        image: apache/airflow:2.9.3
-        imagePullPolicy: IfNotPresent
+      containers:
+      - args:
+        - bash
+        - -c
+        - exec airflow webserver
+        env:
+        - name: AIRFLOW__CORE__FERNET_KEY
+          valueFrom:
+            secretKeyRef:
+              key: fernet-key
+              name: my-airflow-fernet-key
+        - name: AIRFLOW_HOME
+          value: /opt/airflow
+        - name: AIRFLOW__CORE__SQL_ALCHEMY_CONN
+          valueFrom:
+            secretKeyRef:
+              key: connection
+              name: my-airflow-metadata
+        - name: AIRFLOW__DATABASE__SQL_ALCHEMY_CONN
+          valueFrom:
+            secretKeyRef:
+              key: connection
+              name: my-airflow-metadata
+        - name: AIRFLOW_CONN_AIRFLOW_DB
+          valueFrom:
+            secretKeyRef:
+              key: connection
+              name: my-airflow-metadata
+        - name: AIRFLOW__WEBSERVER__SECRET_KEY
+          valueFrom:
+            secretKeyRef:
+              key: webserver-secret-key
+              name: my-airflow-webserver-secret-key
+        - name: AIRFLOW__CELERY__BROKER_URL
+          valueFrom:
+            secretKeyRef:
+              key: connection
+              name: my-airflow-broker-url
+        envFrom: []
+        image: apache/airflow@sha256:<image-digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          failureThreshold: 5
+          httpGet:
+            path: /health
+            port: 8080
+            scheme: HTTP
+          initialDelaySeconds: 15
+          periodSeconds: 10
+          timeoutSeconds: 5
+        name: webserver
+        ports:
+        - containerPort: 8080
+          name: airflow-ui
+        readinessProbe:
+          failureThreshold: 5
+          httpGet:
+            path: /health
+            port: 8080
+            scheme: HTTP
+          initialDelaySeconds: 15
+          periodSeconds: 10
+          timeoutSeconds: 5
+        resources:
+          limits:
+            cpu: 500m
+            memory: 1Gi
+          requests:
+            cpu: 200m
+            memory: 512Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -63,25 +122,38 @@
             drop:
             - ALL
+          readOnlyRootFilesystem: true
+        startupProbe:
+          failureThreshold: 6
+          httpGet:
+            path: /health
+            port: 8080
+            scheme: HTTP
+          periodSeconds: 10
+          timeoutSeconds: 20
         volumeMounts:
-        - name: config
-          mountPath: /opt/airflow/airflow.cfg
+        - mountPath: /opt/airflow/pod_templates/pod_template_file.yaml
+          name: config
+          readOnly: true
+          subPath: pod_template_file.yaml
+        - mountPath: /opt/airflow/airflow.cfg
+          name: config
+          readOnly: true
           subPath: airflow.cfg
-          readOnly: true
-        - name: config
-          mountPath: /opt/airflow/config/airflow_local_settings.py
+        - mountPath: /opt/airflow/config/airflow_local_settings.py
+          name: config
+          readOnly: true
           subPath: airflow_local_settings.py
-          readOnly: true
-        args:
+      initContainers:
+      - args:
         - airflow
         - db
         - check-migrations
         - --migration-wait-timeout=60
-        envFrom: []
         env:
         - name: AIRFLOW__CORE__FERNET_KEY
           valueFrom:
             secretKeyRef:
+              key: fernet-key
               name: my-airflow-fernet-key
-              key: fernet-key
         - name: AIRFLOW_HOME
           value: /opt/airflow
@@ -89,30 +161,37 @@
           valueFrom:
             secretKeyRef:
-              name: my-airflow-metadata
-              key: connection
+              key: connection
+              name: my-airflow-metadata
         - name: AIRFLOW__DATABASE__SQL_ALCHEMY_CONN
           valueFrom:
             secretKeyRef:
-              name: my-airflow-metadata
-              key: connection
+              key: connection
+              name: my-airflow-metadata
         - name: AIRFLOW_CONN_AIRFLOW_DB
           valueFrom:
             secretKeyRef:
-              name: my-airflow-metadata
-              key: connection
+              key: connection
+              name: my-airflow-metadata
         - name: AIRFLOW__WEBSERVER__SECRET_KEY
           valueFrom:
             secretKeyRef:
+              key: webserver-secret-key
               name: my-airflow-webserver-secret-key
-              key: webserver-secret-key
         - name: AIRFLOW__CELERY__BROKER_URL
           valueFrom:
             secretKeyRef:
+              key: connection
               name: my-airflow-broker-url
-              key: connection
-      containers:
-      - name: webserver
-        image: apache/airflow:2.9.3
-        imagePullPolicy: IfNotPresent
+        envFrom: []
+        image: apache/airflow@sha256:<image-digest>
+        imagePullPolicy: Always
+        name: wait-for-airflow-migrations
+        resources:
+          limits:
+            cpu: 500m
+            memory: 1Gi
+          requests:
+            cpu: 200m
+            memory: 512Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -120,87 +199,27 @@
             drop:
             - ALL
-        args:
-        - bash
-        - -c
-        - exec airflow webserver
-        resources: {}
+          readOnlyRootFilesystem: true
         volumeMounts:
-        - name: config
-          mountPath: /opt/airflow/pod_templates/pod_template_file.yaml
-          subPath: pod_template_file.yaml
-          readOnly: true
-        - name: config
-          mountPath: /opt/airflow/airflow.cfg
+        - mountPath: /opt/airflow/airflow.cfg
+          name: config
+          readOnly: true
           subPath: airflow.cfg
-          readOnly: true
-        - name: config
-          mountPath: /opt/airflow/config/airflow_local_settings.py
+        - mountPath: /opt/airflow/config/airflow_local_settings.py
+          name: config
+          readOnly: true
           subPath: airflow_local_settings.py
-          readOnly: true
-        ports:
-        - name: airflow-ui
-          containerPort: 8080
-        livenessProbe:
-          httpGet:
-            path: /health
-            port: 8080
-            scheme: HTTP
-          initialDelaySeconds: 15
-          timeoutSeconds: 5
-          failureThreshold: 5
-          periodSeconds: 10
-        readinessProbe:
-          httpGet:
-            path: /health
-            port: 8080
-            scheme: HTTP
-          initialDelaySeconds: 15
-          timeoutSeconds: 5
-          failureThreshold: 5
-          periodSeconds: 10
-        startupProbe:
-          httpGet:
-            path: /health
-            port: 8080
-            scheme: HTTP
-          timeoutSeconds: 20
-          failureThreshold: 6
-          periodSeconds: 10
-        envFrom: []
-        env:
-        - name: AIRFLOW__CORE__FERNET_KEY
-          valueFrom:
-            secretKeyRef:
-              name: my-airflow-fernet-key
-              key: fernet-key
-        - name: AIRFLOW_HOME
-          value: /opt/airflow
-        - name: AIRFLOW__CORE__SQL_ALCHEMY_CONN
-          valueFrom:
-            secretKeyRef:
-              name: my-airflow-metadata
-              key: connection
-        - name: AIRFLOW__DATABASE__SQL_ALCHEMY_CONN
-          valueFrom:
-            secretKeyRef:
-              name: my-airflow-metadata
-              key: connection
-        - name: AIRFLOW_CONN_AIRFLOW_DB
-          valueFrom:
-            secretKeyRef:
-              name: my-airflow-metadata
-              key: connection
-        - name: AIRFLOW__WEBSERVER__SECRET_KEY
-          valueFrom:
-            secretKeyRef:
-              name: my-airflow-webserver-secret-key
-              key: webserver-secret-key
-        - name: AIRFLOW__CELERY__BROKER_URL
-          valueFrom:
-            secretKeyRef:
-              name: my-airflow-broker-url
-              key: connection
+      nodeSelector: {}
+      restartPolicy: Always
+      securityContext:
+        fsGroup: 0
+        runAsUser: 50000
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-airflow-webserver
+      tolerations: []
+      topologySpreadConstraints: []
+      automountServiceAccountToken: false
       volumes:
-      - name: config
-        configMap:
+      - configMap:
           name: my-airflow-config
+        name: config
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -47,4 +47,5 @@
               topologyKey: kubernetes.io/hostname
             weight: 100
+      automountServiceAccountToken: false
       containers:
       - args:
@@ -85,5 +86,13 @@
               key: connection
               name: my-airflow-broker-url
-        envFrom: []
+        envFrom:
+        - secretRef:
+            name: my-airflow-fernet-key
+        - secretRef:
+            name: my-airflow-metadata
+        - secretRef:
+            name: my-airflow-broker-url
+        - secretRef:
+            name: my-airflow-webserver-secret-key
         image: apache/airflow@sha256:<image-digest>
         imagePullPolicy: Always
@@ -144,4 +153,20 @@
           readOnly: true
           subPath: airflow_local_settings.py
+        - mountPath: /opt/airflow/fernet-key
+          name: fernet-key-volume
+          readOnly: true
+          subPath: fernet-key
+        - mountPath: /opt/airflow/metadata-connection
+          name: metadata-connection-volume
+          readOnly: true
+          subPath: connection
+        - mountPath: /opt/airflow/broker-url-connection
+          name: broker-url-connection-volume
+          readOnly: true
+          subPath: connection
+        - mountPath: /opt/airflow/webserver-secret-key
+          name: webserver-secret-key-volume
+          readOnly: true
+          subPath: webserver-secret-key
       initContainers:
       - args:
@@ -183,5 +208,13 @@
               key: connection
               name: my-airflow-broker-url
-        envFrom: []
+        envFrom:
+        - secretRef:
+            name: my-airflow-fernet-key
+        - secretRef:
+            name: my-airflow-metadata
+        - secretRef:
+            name: my-airflow-broker-url
+        - secretRef:
+            name: my-airflow-webserver-secret-key
         image: apache/airflow@sha256:<image-digest>
         imagePullPolicy: Always
@@ -209,4 +242,20 @@
           readOnly: true
           subPath: airflow_local_settings.py
+        - mountPath: /opt/airflow/fernet-key
+          name: fernet-key-volume
+          readOnly: true
+          subPath: fernet-key
+        - mountPath: /opt/airflow/metadata-connection
+          name: metadata-connection-volume
+          readOnly: true
+          subPath: connection
+        - mountPath: /opt/airflow/broker-url-connection
+          name: broker-url-connection-volume
+          readOnly: true
+          subPath: connection
+        - mountPath: /opt/airflow/webserver-secret-key
+          name: webserver-secret-key-volume
+          readOnly: true
+          subPath: webserver-secret-key
       nodeSelector: {}
       restartPolicy: Always
@@ -219,7 +268,18 @@
       tolerations: []
       topologySpreadConstraints: []
-      automountServiceAccountToken: false
       volumes:
       - configMap:
           name: my-airflow-config
         name: config
+      - name: fernet-key-volume
+        secret:
+          secretName: my-airflow-fernet-key
+      - name: metadata-connection-volume
+        secret:
+          secretName: my-airflow-metadata
+      - name: broker-url-connection-volume
+        secret:
+          secretName: my-airflow-broker-url
+      - name: webserver-secret-key-volume
+        secret:
+          secretName: my-airflow-webserver-secret-key
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -86,13 +86,34 @@
               key: connection
               name: my-airflow-broker-url
-        envFrom:
-        - secretRef:
-            name: my-airflow-fernet-key
-        - secretRef:
-            name: my-airflow-metadata
-        - secretRef:
-            name: my-airflow-broker-url
-        - secretRef:
-            name: my-airflow-webserver-secret-key
+        envFrom: []
+        volumeMounts:
+        - mountPath: /opt/airflow/fernet-key
+          name: fernet-key-volume
+          readOnly: true
+          subPath: fernet-key
+        - mountPath: /opt/airflow/metadata-connection
+          name: metadata-connection-volume
+          readOnly: true
+          subPath: connection
+        - mountPath: /opt/airflow/broker-url-connection
+          name: broker-url-connection-volume
+          readOnly: true
+          subPath: connection
+        - mountPath: /opt/airflow/webserver-secret-key
+          name: webserver-secret-key-volume
+          readOnly: true
+          subPath: webserver-secret-key
+        - mountPath: /opt/airflow/pod_templates/pod_template_file.yaml
+          name: config
+          readOnly: true
+          subPath: pod_template_file.yaml
+        - mountPath: /opt/airflow/airflow.cfg
+          name: config
+          readOnly: true
+          subPath: airflow.cfg
+        - mountPath: /opt/airflow/config/airflow_local_settings.py
+          name: config
+          readOnly: true
+          subPath: airflow_local_settings.py
         image: apache/airflow@sha256:<image-digest>
         imagePullPolicy: Always
@@ -140,33 +161,4 @@
           periodSeconds: 10
           timeoutSeconds: 20
-        volumeMounts:
-        - mountPath: /opt/airflow/pod_templates/pod_template_file.yaml
-          name: config
-          readOnly: true
-          subPath: pod_template_file.yaml
-        - mountPath: /opt/airflow/airflow.cfg
-          name: config
-          readOnly: true
-          subPath: airflow.cfg
-        - mountPath: /opt/airflow/config/airflow_local_settings.py
-          name: config
-          readOnly: true
-          subPath: airflow_local_settings.py
-        - mountPath: /opt/airflow/fernet-key
-          name: fernet-key-volume
-          readOnly: true
-          subPath: fernet-key
-        - mountPath: /opt/airflow/metadata-connection
-          name: metadata-connection-volume
-          readOnly: true
-          subPath: connection
-        - mountPath: /opt/airflow/broker-url-connection
-          name: broker-url-connection-volume
-          readOnly: true
-          subPath: connection
-        - mountPath: /opt/airflow/webserver-secret-key
-          name: webserver-secret-key-volume
-          readOnly: true
-          subPath: webserver-secret-key
       initContainers:
       - args:
@@ -208,13 +200,5 @@
               key: connection
               name: my-airflow-broker-url
-        envFrom:
-        - secretRef:
-            name: my-airflow-fernet-key
-        - secretRef:
-            name: my-airflow-metadata
-        - secretRef:
-            name: my-airflow-broker-url
-        - secretRef:
-            name: my-airflow-webserver-secret-key
+        envFrom: []
         image: apache/airflow@sha256:<image-digest>
         imagePullPolicy: Always
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -54,9 +54,4 @@
         - exec airflow webserver
         env:
-        - name: AIRFLOW__CORE__FERNET_KEY
-          valueFrom:
-            secretKeyRef:
-              key: fernet-key
-              name: my-airflow-fernet-key
         - name: AIRFLOW_HOME
           value: /opt/airflow
@@ -76,9 +71,4 @@
               key: connection
               name: my-airflow-metadata
-        - name: AIRFLOW__WEBSERVER__SECRET_KEY
-          valueFrom:
-            secretKeyRef:
-              key: webserver-secret-key
-              name: my-airflow-webserver-secret-key
         - name: AIRFLOW__CELERY__BROKER_URL
           valueFrom:
@@ -87,33 +77,4 @@
               name: my-airflow-broker-url
         envFrom: []
-        volumeMounts:
-        - mountPath: /opt/airflow/fernet-key
-          name: fernet-key-volume
-          readOnly: true
-          subPath: fernet-key
-        - mountPath: /opt/airflow/metadata-connection
-          name: metadata-connection-volume
-          readOnly: true
-          subPath: connection
-        - mountPath: /opt/airflow/broker-url-connection
-          name: broker-url-connection-volume
-          readOnly: true
-          subPath: connection
-        - mountPath: /opt/airflow/webserver-secret-key
-          name: webserver-secret-key-volume
-          readOnly: true
-          subPath: webserver-secret-key
-        - mountPath: /opt/airflow/pod_templates/pod_template_file.yaml
-          name: config
-          readOnly: true
-          subPath: pod_template_file.yaml
-        - mountPath: /opt/airflow/airflow.cfg
-          name: config
-          readOnly: true
-          subPath: airflow.cfg
-        - mountPath: /opt/airflow/config/airflow_local_settings.py
-          name: config
-          readOnly: true
-          subPath: airflow_local_settings.py
         image: apache/airflow@sha256:<image-digest>
         imagePullPolicy: Always
@@ -161,4 +122,33 @@
           periodSeconds: 10
           timeoutSeconds: 20
+        volumeMounts:
+        - mountPath: /opt/airflow/fernet-key
+          name: fernet-key-volume
+          readOnly: true
+          subPath: fernet-key
+        - mountPath: /opt/airflow/metadata-connection
+          name: metadata-connection-volume
+          readOnly: true
+          subPath: connection
+        - mountPath: /opt/airflow/broker-url-connection
+          name: broker-url-connection-volume
+          readOnly: true
+          subPath: connection
+        - mountPath: /opt/airflow/webserver-secret-key
+          name: webserver-secret-key-volume
+          readOnly: true
+          subPath: webserver-secret-key
+        - mountPath: /opt/airflow/pod_templates/pod_template_file.yaml
+          name: config
+          readOnly: true
+          subPath: pod_template_file.yaml
+        - mountPath: /opt/airflow/airflow.cfg
+          name: config
+          readOnly: true
+          subPath: airflow.cfg
+        - mountPath: /opt/airflow/config/airflow_local_settings.py
+          name: config
+          readOnly: true
+          subPath: airflow_local_settings.py
       initContainers:
       - args:
@@ -168,9 +158,4 @@
         - --migration-wait-timeout=60
         env:
-        - name: AIRFLOW__CORE__FERNET_KEY
-          valueFrom:
-            secretKeyRef:
-              key: fernet-key
-              name: my-airflow-fernet-key
         - name: AIRFLOW_HOME
           value: /opt/airflow
@@ -190,9 +175,4 @@
               key: connection
               name: my-airflow-metadata
-        - name: AIRFLOW__WEBSERVER__SECRET_KEY
-          valueFrom:
-            secretKeyRef:
-              key: webserver-secret-key
-              name: my-airflow-webserver-secret-key
         - name: AIRFLOW__CELERY__BROKER_URL
           valueFrom:
```
</details>

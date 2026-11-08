# case_007 · Deployment `my-airflow-webserver`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 environment variables changed/removed: $.spec.template.spec.containers[0].env.length, $.spec.template.spec.containers[0].env[0].name (+28 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image, $.spec.template.spec.initContainers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts.length, $.spec.template.spec.initContainers[0].volumeMounts.length<br>P1 volumes changed/removed: $.spec.template.spec.volumes.length<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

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
| 1 | 20 | checkov 2, kics 7, kubescape 11 | True |
| 2 | 20 | checkov 2, kics 7, kubescape 11 | True |
| 3 | 17 | checkov 2, kics 6, kubescape 9 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.labels.app.kubernetes.io/component` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/instance` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/managed-by` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/name` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/part-of` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/version` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[0].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[0].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[0].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[1].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[1].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[1].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[2].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[3].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[4].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[4].valueFrom.secretKeyRef.key` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[4].valueFrom.secretKeyRef.name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[5].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[5].valueFrom.secretKeyRef.key` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[5].valueFrom.secretKeyRef.name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].env.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].env[0].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].env[0].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].env[0].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].env[1].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].env[1].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].env[1].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].env[2].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].env[3].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].env[4].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].env[4].valueFrom.secretKeyRef.key` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].env[4].valueFrom.secretKeyRef.name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].env[5].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].env[5].valueFrom.secretKeyRef.key` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].env[5].valueFrom.secretKeyRef.name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[0].resources.limits` | security setting |
| `$.spec.template.spec.initContainers[0].resources.requests` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.initContainers[0].volumeMounts.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |
| `$.spec.template.spec.volumes.length` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,40 +2,46 @@
 kind: Deployment
 metadata:
+  labels:
+    app.kubernetes.io/component: webserver
+    app.kubernetes.io/instance: my-airflow
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: airflow
+    app.kubernetes.io/part-of: airflow
+    app.kubernetes.io/version: 1.15.0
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
+        seccomp.security.alpha.kubernetes.io/pod: docker/default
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
@@ -47,15 +53,70 @@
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
+        image: apache/airflow@sha256:<IMAGE_DIGEST>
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
+            cpu: 250m
+            memory: 512Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -63,25 +124,51 @@
             drop:
             - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 50000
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
+        - mountPath: /etc/fernet-key
+          name: fernet-key-volume
+          readOnly: true
+          subPath: fernet-key
+        - mountPath: /etc/metadata-connection
+          name: metadata-connection-volume
+          readOnly: true
+          subPath: connection
+        - mountPath: /etc/webserver-secret-key
+          name: webserver-secret-key-volume
+          readOnly: true
+          subPath: webserver-secret-key
+        - mountPath: /etc/broker-url-connection
+          name: broker-url-connection-volume
+          readOnly: true
+          subPath: connection
+      initContainers:
+      - args:
         - airflow
         - db
         - check-migrations
         - --migration-wait-timeout=60
-        envFrom: []
         env:
-        - name: AIRFLOW__CORE__FERNET_KEY
-          valueFrom:
-            secretKeyRef:
-              name: my-airflow-fernet-key
-              key: fernet-key
         - name: AIRFLOW_HOME
           value: /opt/airflow
@@ -89,30 +176,37 @@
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
+        image: apache/airflow@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        name: wait-for-airflow-migrations
+        resources:
+          limits:
+            cpu: 500m
+            memory: 1Gi
+          requests:
+            cpu: 250m
+            memory: 512Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -120,87 +214,57 @@
             drop:
             - ALL
-        args:
-        - bash
-        - -c
-        - exec airflow webserver
-        resources: {}
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 50000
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
+        - mountPath: /etc/fernet-key
+          name: fernet-key-volume
+          readOnly: true
+          subPath: fernet-key
+        - mountPath: /etc/metadata-connection
+          name: metadata-connection-volume
+          readOnly: true
+          subPath: connection
+        - mountPath: /etc/webserver-secret-key
+          name: webserver-secret-key-volume
+          readOnly: true
+          subPath: webserver-secret-key
+        - mountPath: /etc/broker-url-connection
+          name: broker-url-connection-volume
+          readOnly: true
+          subPath: connection
+      nodeSelector: {}
+      restartPolicy: Always
+      securityContext:
+        fsGroup: 0
+        runAsNonRoot: true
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
+      - name: webserver-secret-key-volume
+        secret:
+          secretName: my-airflow-webserver-secret-key
+      - name: broker-url-connection-volume
+        secret:
+          secretName: my-airflow-broker-url
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,40 +2,46 @@
 kind: Deployment
 metadata:
+  labels:
+    chart: airflow-1.15.0
+    component: webserver
+    heritage: Helm
+    release: my-airflow
+    tier: airflow
+    app.kubernetes.io/name: airflow
+    app.kubernetes.io/instance: my-airflow
+    app.kubernetes.io/version: 1.15.0
+    app.kubernetes.io/component: webserver
+    app.kubernetes.io/part-of: airflow
+    app.kubernetes.io/managed-by: Helm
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
+        seccomp.security.alpha.kubernetes.io/pod: docker/default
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
@@ -47,15 +53,75 @@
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
+        image: apache/airflow@sha256:<IMAGE_DIGEST>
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
+            cpu: 250m
+            memory: 512Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -63,25 +129,40 @@
             drop:
             - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 50000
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
@@ -89,30 +170,37 @@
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
+        image: apache/airflow@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        name: wait-for-airflow-migrations
+        resources:
+          limits:
+            cpu: 500m
+            memory: 1Gi
+          requests:
+            cpu: 250m
+            memory: 512Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -120,87 +208,27 @@
             drop:
             - ALL
-        args:
-        - bash
-        - -c
-        - exec airflow webserver
-        resources: {}
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 50000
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
+        runAsNonRoot: true
+      serviceAccountName: my-airflow-webserver
+      tolerations: []
+      topologySpreadConstraints: []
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
@@ -3,4 +3,10 @@
 metadata:
   labels:
+    app.kubernetes.io/component: webserver
+    app.kubernetes.io/instance: my-airflow
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: airflow
+    app.kubernetes.io/part-of: airflow
+    app.kubernetes.io/version: 1.15.0
     chart: airflow-1.15.0
     component: webserver
@@ -8,10 +14,4 @@
     release: my-airflow
     tier: airflow
-    app.kubernetes.io/name: airflow
-    app.kubernetes.io/instance: my-airflow
-    app.kubernetes.io/version: 1.15.0
-    app.kubernetes.io/component: webserver
-    app.kubernetes.io/part-of: airflow
-    app.kubernetes.io/managed-by: Helm
   name: my-airflow-webserver
   namespace: my-namespace
@@ -153,4 +153,20 @@
           readOnly: true
           subPath: airflow_local_settings.py
+        - mountPath: /etc/fernet-key
+          name: fernet-key-volume
+          readOnly: true
+          subPath: fernet-key
+        - mountPath: /etc/metadata-connection
+          name: metadata-connection-volume
+          readOnly: true
+          subPath: connection
+        - mountPath: /etc/webserver-secret-key
+          name: webserver-secret-key-volume
+          readOnly: true
+          subPath: webserver-secret-key
+        - mountPath: /etc/broker-url-connection
+          name: broker-url-connection-volume
+          readOnly: true
+          subPath: connection
       initContainers:
       - args:
@@ -220,10 +236,26 @@
           readOnly: true
           subPath: airflow_local_settings.py
+        - mountPath: /etc/fernet-key
+          name: fernet-key-volume
+          readOnly: true
+          subPath: fernet-key
+        - mountPath: /etc/metadata-connection
+          name: metadata-connection-volume
+          readOnly: true
+          subPath: connection
+        - mountPath: /etc/webserver-secret-key
+          name: webserver-secret-key-volume
+          readOnly: true
+          subPath: webserver-secret-key
+        - mountPath: /etc/broker-url-connection
+          name: broker-url-connection-volume
+          readOnly: true
+          subPath: connection
       nodeSelector: {}
       restartPolicy: Always
       securityContext:
         fsGroup: 0
+        runAsNonRoot: true
         runAsUser: 50000
-        runAsNonRoot: true
       serviceAccountName: my-airflow-webserver
       tolerations: []
@@ -233,2 +265,14 @@
           name: my-airflow-config
         name: config
+      - name: fernet-key-volume
+        secret:
+          secretName: my-airflow-fernet-key
+      - name: metadata-connection-volume
+        secret:
+          secretName: my-airflow-metadata
+      - name: webserver-secret-key-volume
+        secret:
+          secretName: my-airflow-webserver-secret-key
+      - name: broker-url-connection-volume
+        secret:
+          secretName: my-airflow-broker-url
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -60,9 +60,4 @@
         - exec airflow webserver
         env:
-        - name: AIRFLOW__CORE__FERNET_KEY
-          valueFrom:
-            secretKeyRef:
-              key: fernet-key
-              name: my-airflow-fernet-key
         - name: AIRFLOW_HOME
           value: /opt/airflow
@@ -176,9 +171,4 @@
         - --migration-wait-timeout=60
         env:
-        - name: AIRFLOW__CORE__FERNET_KEY
-          valueFrom:
-            secretKeyRef:
-              key: fernet-key
-              name: my-airflow-fernet-key
         - name: AIRFLOW_HOME
           value: /opt/airflow
@@ -258,4 +248,6 @@
         runAsNonRoot: true
         runAsUser: 50000
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccountName: my-airflow-webserver
       tolerations: []
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -38,4 +38,5 @@
         checksum/webserver-config: 2f3fdfd294a37094d2abee43b2b09888a5c195ee03414996bf99a4681658af94
         checksum/webserver-secret-key: 8029791237fe9d626d3f3534774fbdca17116f77d618245186c8282103e7c2bc
+        container.apparmor.security.beta.kubernetes.io/webserver: runtime/default
         seccomp.security.alpha.kubernetes.io/pod: docker/default
       labels:
```
</details>

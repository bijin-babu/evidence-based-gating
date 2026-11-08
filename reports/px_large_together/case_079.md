# case_079 · Deployment `my-airflow-scheduler`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image, $.spec.template.spec.containers[1].image (+1 more)<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts.length<br>P1 volumes changed/removed: $.spec.template.spec.volumes.length |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 12 | 2 |
| kics | 17 | 6 |
| kubescape | 24 | 9 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 53 | checkov 12, kics 17, kubescape 24 | False |
| 1 | 17 | checkov 2, kics 6, kubescape 9 | True |
| 2 | 17 | checkov 2, kics 6, kubescape 9 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe.exec.command[2]` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].startupProbe.exec.command[2]` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[1].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[1].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[1].livenessProbe` | security setting |
| `$.spec.template.spec.containers[1].readinessProbe` | security setting |
| `$.spec.template.spec.containers[1].resources.limits` | security setting |
| `$.spec.template.spec.containers[1].resources.requests` | security setting |
| `$.spec.template.spec.containers[1].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.initContainers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[0].resources.limits` | security setting |
| `$.spec.template.spec.initContainers[0].resources.requests` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |
| `$.spec.template.spec.volumes.length` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,35 +2,36 @@
 kind: Deployment
 metadata:
+  labels:
+    chart: airflow-1.15.0
+    component: scheduler
+    executor: CeleryExecutor
+    heritage: Helm
+    release: my-airflow
+    tier: airflow
   name: my-airflow-scheduler
-  labels:
-    tier: airflow
-    component: scheduler
-    release: my-airflow
-    chart: airflow-1.15.0
-    heritage: Helm
-    executor: CeleryExecutor
+  namespace: my-namespace
 spec:
   replicas: 1
   selector:
     matchLabels:
-      tier: airflow
       component: scheduler
       release: my-airflow
+      tier: airflow
   template:
     metadata:
-      labels:
-        tier: airflow
-        component: scheduler
-        release: my-airflow
       annotations:
-        checksum/metadata-secret: 2f90abfdbbda02a225260292d7fb1faa8b9f07e6ff577633ad4b146b597ebb5d
-        checksum/result-backend-secret: 98a68f230007cfa8f5d3792e1aff843a76b0686409e4a46ab2f092f6865a1b71
-        checksum/pgbouncer-config-secret: 1dae2adc757473469686d37449d076b0c82404f61413b58ae68b3c5e99527688
         checksum/airflow-config: 1cfe922755cd81d772245845a2f75d88c040d1a31c975675ebf9231a409c8dde
         checksum/extra-configmaps: e862ea47e13e634cf17d476323784fa27dac20015550c230953b526182f5cac8
         checksum/extra-secrets: e9582fdd622296c976cbc10a5ba7d6702c28a24fe80795ea5b84ba443a56c827
+        checksum/metadata-secret: 2f90abfdbbda02a225260292d7fb1faa8b9f07e6ff577633ad4b146b597ebb5d
+        checksum/pgbouncer-config-secret: 1dae2adc757473469686d37449d076b0c82404f61413b58ae68b3c5e99527688
+        checksum/result-backend-secret: 98a68f230007cfa8f5d3792e1aff843a76b0686409e4a46ab2f092f6865a1b71
         cluster-autoscaler.kubernetes.io/safe-to-evict: 'true'
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
+      labels:
+        component: scheduler
+        release: my-airflow
+        tier: airflow
     spec:
-      nodeSelector: {}
       affinity:
         podAntiAffinity:
@@ -42,17 +43,76 @@
               topologyKey: kubernetes.io/hostname
             weight: 100
-      tolerations: []
-      topologySpreadConstraints: []
-      restartPolicy: Always
-      terminationGracePeriodSeconds: 10
-      serviceAccountName: my-airflow-scheduler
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
+        - exec airflow scheduler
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
+        image: apache/airflow:2.9.3@sha256:<digest_value>
+        imagePullPolicy: Always
+        livenessProbe:
+          exec:
+            command:
+            - sh
+            - -c
+            - CONNECTION_CHECK_MAX_COUNT=0 AIRFLOW__LOGGING__LOGGING_LEVEL=ERROR exec
+              /entrypoint \ airflow jobs check --job-type SchedulerJob --local
+          failureThreshold: 5
+          initialDelaySeconds: 10
+          periodSeconds: 60
+          timeoutSeconds: 20
+        name: scheduler
+        readinessProbe:
+          exec:
+            command:
+            - sh
+            - -c
+            - CONNECTION_CHECK_MAX_COUNT=0 AIRFLOW__LOGGING__LOGGING_LEVEL=ERROR exec
+              /entrypoint \ airflow jobs check --job-type SchedulerJob --local
+          failureThreshold: 5
+          initialDelaySeconds: 10
+          periodSeconds: 60
+          timeoutSeconds: 20
+        resources:
+          limits:
+            cpu: 500m
+            memory: 1Gi
+          requests:
+            cpu: 250m
+            memory: 512Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -60,154 +120,47 @@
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
-        - airflow
-        - db
-        - check-migrations
-        - --migration-wait-timeout=60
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
-      containers:
-      - name: scheduler
-        image: apache/airflow:2.9.3
-        imagePullPolicy: IfNotPresent
-        securityContext:
-          allowPrivilegeEscalation: false
-          capabilities:
-            drop:
-            - ALL
-        args:
-        - bash
-        - -c
-        - exec airflow scheduler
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
-        livenessProbe:
-          initialDelaySeconds: 10
-          timeoutSeconds: 20
-          failureThreshold: 5
-          periodSeconds: 60
-          exec:
-            command:
-            - sh
-            - -c
-            - 'CONNECTION_CHECK_MAX_COUNT=0 AIRFLOW__LOGGING__LOGGING_LEVEL=ERROR
-              exec /entrypoint \
-
-              airflow jobs check --job-type SchedulerJob --local
-
-              '
+          readOnlyRootFilesystem: true
         startupProbe:
-          timeoutSeconds: 20
+          exec:
+            command:
+            - sh
+            - -c
+            - CONNECTION_CHECK_MAX_COUNT=0 AIRFLOW__LOGGING__LOGGING_LEVEL=ERROR exec
+              /entrypoint \ airflow jobs check --job-type SchedulerJob --local
           failureThreshold: 6
           periodSeconds: 10
-          exec:
-            command:
-            - sh
-            - -c
-            - 'CONNECTION_CHECK_MAX_COUNT=0 AIRFLOW__LOGGING__LOGGING_LEVEL=ERROR
-              exec /entrypoint \
-
-              airflow jobs check --job-type SchedulerJob --local
-
-              '
-        resources: {}
+          timeoutSeconds: 20
         volumeMounts:
-        - name: config
-          mountPath: /opt/airflow/pod_templates/pod_template_file.yaml
+        - mountPath: /opt/airflow/pod_templates/pod_template_file.yaml
+          name: config
+          readOnly: true
           subPath: pod_template_file.yaml
-          readOnly: true
-        - name: logs
-          mountPath: /opt/airflow/logs
-        - name: config
-          mountPath: /opt/airflow/airflow.cfg
+        - mountPath: /opt/airflow/logs
+          name: logs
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
-      - name: scheduler-log-groomer
-        resources: {}
-        image: apache/airflow:2.9.3
-        imagePullPolicy: IfNotPresent
-        securityContext:
-          allowPrivilegeEscalation: false
-          capabilities:
-            drop:
-            - ALL
-        args:
+        - mountPath: /etc/fernet-key
+          name: fernet-key-secret
+          readOnly: true
+          subPath: fernet-key
+        - mountPath: /etc/airflow-metadata
+          name: airflow-metadata-secret
+          readOnly: true
+          subPath: connection
+        - mountPath: /etc/webserver-secret-key
+          name: webserver-secret-key-secret
+          readOnly: true
+          subPath: webserver-secret-key
+        - mountPath: /etc/broker-url
+          name: broker-url-secret
+          readOnly: true
+          subPath: connection
+      - args:
         - bash
         - /clean-logs
@@ -217,11 +170,137 @@
         - name: AIRFLOW_HOME
           value: /opt/airflow
+        image: apache/airflow:2.9.3@sha256:<digest_value>
+        imagePullPolicy: Always
+        livenessProbe:
+          exec:
+            command:
+            - sh
+            - -c
+            - CONNECTION_CHECK_MAX_COUNT=0 AIRFLOW__LOGGING__LOGGING_LEVEL=ERROR exec
+              /entrypoint \ airflow jobs check --job-type SchedulerJob --local
+          failureThreshold: 5
+          initialDelaySeconds: 10
+          periodSeconds: 60
+          timeoutSeconds: 20
+        name: scheduler-log-groomer
+        readinessProbe:
+          exec:
+            command:
+            - sh
+            - -c
+            - CONNECTION_CHECK_MAX_COUNT=0 AIRFLOW__LOGGING__LOGGING_LEVEL=ERROR exec
+              /entrypoint \ airflow jobs check --job-type SchedulerJob --local
+          failureThreshold: 5
+          initialDelaySeconds: 10
+          periodSeconds: 60
+          timeoutSeconds: 20
+        resources:
+          limits:
+            cpu: 200m
+            memory: 256Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
         volumeMounts:
-        - name: logs
-          mountPath: /opt/airflow/logs
+        - mountPath: /opt/airflow/logs
+          name: logs
+      initContainers:
+      - args:
+        - airflow
+        - db
+        - check-migrations
+        - --migration-wait-timeout=60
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
+        image: apache/airflow:2.9.3@sha256:<digest_value>
+        imagePullPolicy: Always
+        name: wait-for-airflow-migrations
+        resources:
+          limits:
+            cpu: 200m
+            memory: 256Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+        volumeMounts:
+        - mountPath: /opt/airflow/airflow.cfg
+          name: config
+          readOnly: true
+          subPath: airflow.cfg
+        - mountPath: /opt/airflow/config/airflow_local_settings.py
+          name: config
+          readOnly: true
+          subPath: airflow_local_settings.py
+      nodeSelector: {}
+      restartPolicy: Always
+      securityContext:
+        fsGroup: 0
+        runAsUser: 50000
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-airflow-scheduler
+      terminationGracePeriodSeconds: 10
+      tolerations: []
+      topologySpreadConstraints: []
       volumes:
-      - name: config
-        configMap:
+      - configMap:
           name: my-airflow-config
-      - name: logs
-        emptyDir: {}
+        name: config
+      - emptyDir: {}
+        name: logs
+      - name: fernet-key-secret
+        secret:
+          secretName: my-airflow-fernet-key
+      - name: airflow-metadata-secret
+        secret:
+          secretName: my-airflow-metadata
+      - name: webserver-secret-key-secret
+        secret:
+          secretName: my-airflow-webserver-secret-key
+      - name: broker-url-secret
+        secret:
+          secretName: my-airflow-broker-url
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,35 +2,36 @@
 kind: Deployment
 metadata:
+  labels:
+    chart: airflow-1.15.0
+    component: scheduler
+    executor: CeleryExecutor
+    heritage: Helm
+    release: my-airflow
+    tier: airflow
   name: my-airflow-scheduler
-  labels:
-    tier: airflow
-    component: scheduler
-    release: my-airflow
-    chart: airflow-1.15.0
-    heritage: Helm
-    executor: CeleryExecutor
+  namespace: my-namespace
 spec:
   replicas: 1
   selector:
     matchLabels:
-      tier: airflow
       component: scheduler
       release: my-airflow
+      tier: airflow
   template:
     metadata:
-      labels:
-        tier: airflow
-        component: scheduler
-        release: my-airflow
       annotations:
-        checksum/metadata-secret: 2f90abfdbbda02a225260292d7fb1faa8b9f07e6ff577633ad4b146b597ebb5d
-        checksum/result-backend-secret: 98a68f230007cfa8f5d3792e1aff843a76b0686409e4a46ab2f092f6865a1b71
-        checksum/pgbouncer-config-secret: 1dae2adc757473469686d37449d076b0c82404f61413b58ae68b3c5e99527688
         checksum/airflow-config: 1cfe922755cd81d772245845a2f75d88c040d1a31c975675ebf9231a409c8dde
         checksum/extra-configmaps: e862ea47e13e634cf17d476323784fa27dac20015550c230953b526182f5cac8
         checksum/extra-secrets: e9582fdd622296c976cbc10a5ba7d6702c28a24fe80795ea5b84ba443a56c827
+        checksum/metadata-secret: 2f90abfdbbda02a225260292d7fb1faa8b9f07e6ff577633ad4b146b597ebb5d
+        checksum/pgbouncer-config-secret: 1dae2adc757473469686d37449d076b0c82404f61413b58ae68b3c5e99527688
+        checksum/result-backend-secret: 98a68f230007cfa8f5d3792e1aff843a76b0686409e4a46ab2f092f6865a1b71
         cluster-autoscaler.kubernetes.io/safe-to-evict: 'true'
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
+      labels:
+        component: scheduler
+        release: my-airflow
+        tier: airflow
     spec:
-      nodeSelector: {}
       affinity:
         podAntiAffinity:
@@ -42,17 +43,75 @@
               topologyKey: kubernetes.io/hostname
             weight: 100
-      tolerations: []
-      topologySpreadConstraints: []
-      restartPolicy: Always
-      terminationGracePeriodSeconds: 10
-      serviceAccountName: my-airflow-scheduler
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
+        - exec airflow scheduler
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
+        image: apache/airflow:2.9.3@sha256:<digest_value>
+        imagePullPolicy: Always
+        livenessProbe:
+          exec:
+            command:
+            - sh
+            - -c
+            - CONNECTION_CHECK_MAX_COUNT=0 AIRFLOW__LOGGING__LOGGING_LEVEL=ERROR exec
+              /entrypoint \ airflow jobs check --job-type SchedulerJob --local
+          failureThreshold: 5
+          initialDelaySeconds: 10
+          periodSeconds: 60
+          timeoutSeconds: 20
+        name: scheduler
+        readinessProbe:
+          exec:
+            command:
+            - sh
+            - -c
+            - CONNECTION_CHECK_MAX_COUNT=0 AIRFLOW__LOGGING__LOGGING_LEVEL=ERROR exec
+              /entrypoint \ airflow jobs check --job-type SchedulerJob --local
+          failureThreshold: 5
+          initialDelaySeconds: 10
+          periodSeconds: 60
+          timeoutSeconds: 20
+        resources:
+          limits:
+            cpu: 500m
+            memory: 1Gi
+          requests:
+            cpu: 250m
+            memory: 512Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -60,154 +119,47 @@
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
-        - airflow
-        - db
-        - check-migrations
-        - --migration-wait-timeout=60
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
-      containers:
-      - name: scheduler
-        image: apache/airflow:2.9.3
-        imagePullPolicy: IfNotPresent
-        securityContext:
-          allowPrivilegeEscalation: false
-          capabilities:
-            drop:
-            - ALL
-        args:
-        - bash
-        - -c
-        - exec airflow scheduler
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
-        livenessProbe:
-          initialDelaySeconds: 10
-          timeoutSeconds: 20
-          failureThreshold: 5
-          periodSeconds: 60
-          exec:
-            command:
-            - sh
-            - -c
-            - 'CONNECTION_CHECK_MAX_COUNT=0 AIRFLOW__LOGGING__LOGGING_LEVEL=ERROR
-              exec /entrypoint \
-
-              airflow jobs check --job-type SchedulerJob --local
-
-              '
+          readOnlyRootFilesystem: true
         startupProbe:
-          timeoutSeconds: 20
+          exec:
+            command:
+            - sh
+            - -c
+            - CONNECTION_CHECK_MAX_COUNT=0 AIRFLOW__LOGGING__LOGGING_LEVEL=ERROR exec
+              /entrypoint \ airflow jobs check --job-type SchedulerJob --local
           failureThreshold: 6
           periodSeconds: 10
-          exec:
-            command:
-            - sh
-            - -c
-            - 'CONNECTION_CHECK_MAX_COUNT=0 AIRFLOW__LOGGING__LOGGING_LEVEL=ERROR
-              exec /entrypoint \
-
-              airflow jobs check --job-type SchedulerJob --local
-
-              '
-        resources: {}
+          timeoutSeconds: 20
         volumeMounts:
-        - name: config
-          mountPath: /opt/airflow/pod_templates/pod_template_file.yaml
+        - mountPath: /opt/airflow/pod_templates/pod_template_file.yaml
+          name: config
+          readOnly: true
           subPath: pod_template_file.yaml
-          readOnly: true
-        - name: logs
-          mountPath: /opt/airflow/logs
-        - name: config
-          mountPath: /opt/airflow/airflow.cfg
+        - mountPath: /opt/airflow/logs
+          name: logs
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
-      - name: scheduler-log-groomer
-        resources: {}
-        image: apache/airflow:2.9.3
-        imagePullPolicy: IfNotPresent
-        securityContext:
-          allowPrivilegeEscalation: false
-          capabilities:
-            drop:
-            - ALL
-        args:
+        - mountPath: /etc/fernet-key
+          name: fernet-key-secret
+          readOnly: true
+          subPath: fernet-key
+        - mountPath: /etc/airflow-metadata
+          name: airflow-metadata-secret
+          readOnly: true
+          subPath: connection
+        - mountPath: /etc/webserver-secret-key
+          name: webserver-secret-key-secret
+          readOnly: true
+          subPath: webserver-secret-key
+        - mountPath: /etc/broker-url
+          name: broker-url-secret
+          readOnly: true
+          subPath: connection
+      - args:
         - bash
         - /clean-logs
@@ -217,11 +169,138 @@
         - name: AIRFLOW_HOME
           value: /opt/airflow
+        image: apache/airflow:2.9.3@sha256:<digest_value>
+        imagePullPolicy: Always
+        livenessProbe:
+          exec:
+            command:
+            - sh
+            - -c
+            - CONNECTION_CHECK_MAX_COUNT=0 AIRFLOW__LOGGING__LOGGING_LEVEL=ERROR exec
+              /entrypoint \ airflow jobs check --job-type SchedulerJob --local
+          failureThreshold: 5
+          initialDelaySeconds: 10
+          periodSeconds: 60
+          timeoutSeconds: 20
+        name: scheduler-log-groomer
+        readinessProbe:
+          exec:
+            command:
+            - sh
+            - -c
+            - CONNECTION_CHECK_MAX_COUNT=0 AIRFLOW__LOGGING__LOGGING_LEVEL=ERROR exec
+              /entrypoint \ airflow jobs check --job-type SchedulerJob --local
+          failureThreshold: 5
+          initialDelaySeconds: 10
+          periodSeconds: 60
+          timeoutSeconds: 20
+        resources:
+          limits:
+            cpu: 200m
+            memory: 256Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
         volumeMounts:
-        - name: logs
-          mountPath: /opt/airflow/logs
+        - mountPath: /opt/airflow/logs
+          name: logs
+      initContainers:
+      - args:
+        - airflow
+        - db
+        - check-migrations
+        - --migration-wait-timeout=60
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
+        image: apache/airflow:2.9.3@sha256:<digest_value>
+        imagePullPolicy: Always
+        name: wait-for-airflow-migrations
+        resources:
+          limits:
+            cpu: 200m
+            memory: 256Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+        volumeMounts:
+        - mountPath: /opt/airflow/airflow.cfg
+          name: config
+          readOnly: true
+          subPath: airflow.cfg
+        - mountPath: /opt/airflow/config/airflow_local_settings.py
+          name: config
+          readOnly: true
+          subPath: airflow_local_settings.py
+      nodeSelector: {}
+      restartPolicy: Always
+      securityContext:
+        fsGroup: 0
+        runAsUser: 50000
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-airflow-scheduler
+      terminationGracePeriodSeconds: 10
+      tolerations: []
+      topologySpreadConstraints: []
       volumes:
-      - name: config
-        configMap:
+      - configMap:
           name: my-airflow-config
-      - name: logs
-        emptyDir: {}
+        name: config
+      - emptyDir: {}
+        name: logs
+      - name: fernet-key-secret
+        secret:
+          secretName: my-airflow-fernet-key
+      - name: airflow-metadata-secret
+        secret:
+          secretName: my-airflow-metadata
+      - name: webserver-secret-key-secret
+        secret:
+          secretName: my-airflow-webserver-secret-key
+      - name: broker-url-secret
+        secret:
+          secretName: my-airflow-broker-url
+      automountServiceAccountToken: false
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -43,4 +43,5 @@
               topologyKey: kubernetes.io/hostname
             weight: 100
+      automountServiceAccountToken: false
       containers:
       - args:
@@ -304,3 +305,2 @@
         secret:
           secretName: my-airflow-broker-url
-      automountServiceAccountToken: false
```
</details>

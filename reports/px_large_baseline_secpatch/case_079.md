# case_079 · Deployment `my-airflow-scheduler`
*px_large_baseline_secpatch · proposed repair from px_large_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod automountServiceAccountToken = false
- container scheduler: securityContext
- container scheduler: resources
- container scheduler: livenessProbe
- container scheduler: readinessProbe
- container scheduler: startupProbe
- container scheduler: imagePullPolicy
- container scheduler-log-groomer: securityContext
- container scheduler-log-groomer: resources
- container scheduler-log-groomer: imagePullPolicy
- container wait-for-airflow-migrations: securityContext
- container wait-for-airflow-migrations: resources
- container wait-for-airflow-migrations: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (3):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.containers[0].volumeMounts.length`
- `$.spec.template.spec.volumes.length`

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe.exec.command[2]` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].startupProbe.exec.command[2]` | security setting |
| `$.spec.template.spec.containers[1].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[1].resources.limits` | security setting |
| `$.spec.template.spec.containers[1].resources.requests` | security setting |
| `$.spec.template.spec.containers[1].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.initContainers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[0].resources.limits` | security setting |
| `$.spec.template.spec.initContainers[0].resources.requests` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.readOnlyRootFilesystem` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -31,4 +31,5 @@
         checksum/extra-secrets: e9582fdd622296c976cbc10a5ba7d6702c28a24fe80795ea5b84ba443a56c827
         cluster-autoscaler.kubernetes.io/safe-to-evict: 'true'
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       nodeSelector: {}
@@ -52,7 +53,13 @@
       initContainers:
       - name: wait-for-airflow-migrations
-        resources: {}
+        resources:
+          limits:
+            cpu: 200m
+            memory: 256Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
         image: apache/airflow:2.9.3
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
           allowPrivilegeEscalation: false
@@ -60,4 +67,5 @@
             drop:
             - ALL
+          readOnlyRootFilesystem: true
         volumeMounts:
         - name: config
@@ -111,5 +119,5 @@
       - name: scheduler
         image: apache/airflow:2.9.3
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
           allowPrivilegeEscalation: false
@@ -117,4 +125,5 @@
             drop:
             - ALL
+          readOnlyRootFilesystem: true
         args:
         - bash
@@ -156,8 +165,4 @@
               key: connection
         livenessProbe:
-          initialDelaySeconds: 10
-          timeoutSeconds: 20
-          failureThreshold: 5
-          periodSeconds: 60
           exec:
             command:
@@ -165,13 +170,10 @@
             - -c
             - 'CONNECTION_CHECK_MAX_COUNT=0 AIRFLOW__LOGGING__LOGGING_LEVEL=ERROR
-              exec /entrypoint \
-
-              airflow jobs check --job-type SchedulerJob --local
-
-              '
+              exec /entrypoint \ airflow jobs check --job-type SchedulerJob --local '
+          failureThreshold: 5
+          initialDelaySeconds: 10
+          periodSeconds: 60
+          timeoutSeconds: 20
         startupProbe:
-          timeoutSeconds: 20
-          failureThreshold: 6
-          periodSeconds: 10
           exec:
             command:
@@ -179,10 +181,15 @@
             - -c
             - 'CONNECTION_CHECK_MAX_COUNT=0 AIRFLOW__LOGGING__LOGGING_LEVEL=ERROR
-              exec /entrypoint \
-
-              airflow jobs check --job-type SchedulerJob --local
-
-              '
-        resources: {}
+              exec /entrypoint \ airflow jobs check --job-type SchedulerJob --local '
+          failureThreshold: 6
+          periodSeconds: 10
+          timeoutSeconds: 20
+        resources:
+          limits:
+            cpu: 500m
+            memory: 1Gi
+          requests:
+            cpu: 250m
+            memory: 512Mi
         volumeMounts:
         - name: config
@@ -200,8 +207,25 @@
           subPath: airflow_local_settings.py
           readOnly: true
+        readinessProbe:
+          exec:
+            command:
+            - sh
+            - -c
+            - 'CONNECTION_CHECK_MAX_COUNT=0 AIRFLOW__LOGGING__LOGGING_LEVEL=ERROR
+              exec /entrypoint \ airflow jobs check --job-type SchedulerJob --local '
+          failureThreshold: 3
+          initialDelaySeconds: 10
+          periodSeconds: 10
+          timeoutSeconds: 20
       - name: scheduler-log-groomer
-        resources: {}
+        resources:
+          limits:
+            cpu: 200m
+            memory: 256Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
         image: apache/airflow:2.9.3
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
           allowPrivilegeEscalation: false
@@ -209,4 +233,5 @@
             drop:
             - ALL
+          readOnlyRootFilesystem: true
         args:
         - bash
@@ -226,2 +251,3 @@
       - name: logs
         emptyDir: {}
+      automountServiceAccountToken: false
```

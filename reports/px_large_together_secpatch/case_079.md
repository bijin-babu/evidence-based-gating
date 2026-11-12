# case_079 · Deployment `my-airflow-scheduler`
*px_large_together_secpatch · proposed repair from px_large_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container scheduler: securityContext
- container scheduler: resources
- container scheduler: livenessProbe
- container scheduler: readinessProbe
- container scheduler: startupProbe
- container scheduler: imagePullPolicy
- container scheduler-log-groomer: securityContext
- container scheduler-log-groomer: resources
- container scheduler-log-groomer: livenessProbe
- container scheduler-log-groomer: readinessProbe
- container scheduler-log-groomer: imagePullPolicy
- container wait-for-airflow-migrations: securityContext
- container wait-for-airflow-migrations: resources
- container wait-for-airflow-migrations: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (3):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.containers[0].volumeMounts.length`
- `$.spec.template.spec.volumes.length`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 12 | 2 |
| kics | 17 | 6 |
| kubescape | 24 | 9 |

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
| `$.spec.template.spec.containers[1].livenessProbe` | security setting |
| `$.spec.template.spec.containers[1].readinessProbe` | security setting |
| `$.spec.template.spec.containers[1].resources.limits` | security setting |
| `$.spec.template.spec.containers[1].resources.requests` | security setting |
| `$.spec.template.spec.containers[1].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.initContainers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[0].resources.limits` | security setting |
| `$.spec.template.spec.initContainers[0].resources.requests` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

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
@@ -48,11 +49,19 @@
       serviceAccountName: my-airflow-scheduler
       securityContext:
+        fsGroup: 0
         runAsUser: 50000
-        fsGroup: 0
+        seccompProfile:
+          type: RuntimeDefault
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
@@ -60,4 +69,5 @@
             drop:
             - ALL
+          readOnlyRootFilesystem: true
         volumeMounts:
         - name: config
@@ -111,5 +121,5 @@
       - name: scheduler
         image: apache/airflow:2.9.3
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
           allowPrivilegeEscalation: false
@@ -117,4 +127,5 @@
             drop:
             - ALL
+          readOnlyRootFilesystem: true
         args:
         - bash
@@ -156,33 +167,31 @@
               key: connection
         livenessProbe:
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
+        resources:
+          limits:
+            cpu: 500m
+            memory: 1Gi
+          requests:
+            cpu: 250m
+            memory: 512Mi
         volumeMounts:
         - name: config
@@ -200,8 +209,25 @@
           subPath: airflow_local_settings.py
           readOnly: true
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
@@ -209,4 +235,5 @@
             drop:
             - ALL
+          readOnlyRootFilesystem: true
         args:
         - bash
@@ -220,4 +247,26 @@
         - name: logs
           mountPath: /opt/airflow/logs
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
       volumes:
       - name: config
@@ -226,2 +275,3 @@
       - name: logs
         emptyDir: {}
+      automountServiceAccountToken: false
```

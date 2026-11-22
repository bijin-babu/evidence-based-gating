# case_076 · StatefulSet `my-airflow-triggerer`
*px_large2_chain_secpatch · proposed repair from px_large2_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container triggerer: securityContext
- container triggerer: resources
- container triggerer: livenessProbe
- container triggerer: readinessProbe
- container triggerer: imagePullPolicy
- container triggerer-log-groomer: securityContext
- container triggerer-log-groomer: resources
- container triggerer-log-groomer: livenessProbe
- container triggerer-log-groomer: readinessProbe
- container triggerer-log-groomer: imagePullPolicy
- container wait-for-airflow-migrations: securityContext
- container wait-for-airflow-migrations: resources
- container wait-for-airflow-migrations: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (10):** review these by hand if they are needed

- `$.metadata.labels.app.kubernetes.io/component`
- `$.metadata.labels.app.kubernetes.io/instance`
- `$.metadata.labels.app.kubernetes.io/managed-by`
- `$.metadata.labels.app.kubernetes.io/name`
- `$.metadata.labels.app.kubernetes.io/part-of`
- `$.metadata.labels.app.kubernetes.io/version`
- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers[0].volumeMounts.length`
- `$.spec.template.spec.volumes.length`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 12 | 2 |
| kics | 19 | 8 |
| kubescape | 24 | 9 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe.exec.command[2]` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[1].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[1].livenessProbe` | security setting |
| `$.spec.template.spec.containers[1].readinessProbe` | security setting |
| `$.spec.template.spec.containers[1].resources.limits` | security setting |
| `$.spec.template.spec.containers[1].resources.requests` | security setting |
| `$.spec.template.spec.containers[1].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[1].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.initContainers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[0].resources.limits` | security setting |
| `$.spec.template.spec.initContainers[0].resources.requests` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.fsGroup` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -47,11 +47,20 @@
       serviceAccountName: my-airflow-triggerer
       securityContext:
-        runAsUser: 50000
-        fsGroup: 0
+        fsGroup: 1000
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       initContainers:
       - name: wait-for-airflow-migrations
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 1Gi
+          requests:
+            cpu: 250m
+            memory: 512Mi
         image: apache/airflow:2.9.3
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
           allowPrivilegeEscalation: false
@@ -59,4 +68,6 @@
             drop:
             - ALL
+          readOnlyRootFilesystem: true
+          runAsUser: 10000
         volumeMounts:
         - name: config
@@ -110,5 +121,5 @@
       - name: triggerer
         image: apache/airflow:2.9.3
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
           allowPrivilegeEscalation: false
@@ -116,9 +127,17 @@
             drop:
             - ALL
+          readOnlyRootFilesystem: true
+          runAsUser: 10000
         args:
         - bash
         - -c
         - exec airflow triggerer
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 1Gi
+          requests:
+            cpu: 250m
+            memory: 512Mi
         volumeMounts:
         - name: logs
@@ -167,25 +186,38 @@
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
-              airflow jobs check --job-type TriggererJob --local
-
-              '
+          exec:
+            command:
+            - sh
+            - -c
+            - 'CONNECTION_CHECK_MAX_COUNT=0 AIRFLOW__LOGGING__LOGGING_LEVEL=ERROR
+              exec /entrypoint \ airflow jobs check --job-type TriggererJob --local '
+          failureThreshold: 5
+          initialDelaySeconds: 10
+          periodSeconds: 60
+          timeoutSeconds: 20
         ports:
         - name: triggerer-logs
           containerPort: 8794
+        readinessProbe:
+          exec:
+            command:
+            - sh
+            - -c
+            - 'CONNECTION_CHECK_MAX_COUNT=0 AIRFLOW__LOGGING__LOGGING_LEVEL=ERROR
+              exec /entrypoint \ airflow jobs check --job-type TriggererJob --local '
+          failureThreshold: 5
+          initialDelaySeconds: 10
+          periodSeconds: 60
+          timeoutSeconds: 20
       - name: triggerer-log-groomer
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 1Gi
+          requests:
+            cpu: 250m
+            memory: 512Mi
         image: apache/airflow:2.9.3
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
           allowPrivilegeEscalation: false
@@ -193,4 +225,6 @@
             drop:
             - ALL
+          readOnlyRootFilesystem: true
+          runAsUser: 10000
         args:
         - bash
@@ -204,4 +238,26 @@
         - name: logs
           mountPath: /opt/airflow/logs
+        livenessProbe:
+          exec:
+            command:
+            - sh
+            - -c
+            - 'CONNECTION_CHECK_MAX_COUNT=0 AIRFLOW__LOGGING__LOGGING_LEVEL=ERROR
+              exec /entrypoint \ airflow jobs check --job-type TriggererJob --local '
+          failureThreshold: 5
+          initialDelaySeconds: 10
+          periodSeconds: 60
+          timeoutSeconds: 20
+        readinessProbe:
+          exec:
+            command:
+            - sh
+            - -c
+            - 'CONNECTION_CHECK_MAX_COUNT=0 AIRFLOW__LOGGING__LOGGING_LEVEL=ERROR
+              exec /entrypoint \ airflow jobs check --job-type TriggererJob --local '
+          failureThreshold: 5
+          initialDelaySeconds: 10
+          periodSeconds: 60
+          timeoutSeconds: 20
       volumes:
       - name: config
```

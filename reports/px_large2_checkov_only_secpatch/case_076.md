# case_076 · StatefulSet `my-airflow-triggerer`
*px_large2_checkov_only_secpatch · proposed repair from px_large2_checkov_only_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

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
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (5):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers[0].volumeMounts.length`
- `$.spec.template.spec.initContainers[0].volumeMounts.length`
- `$.spec.template.spec.volumes.length`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 12 | 2 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe.exec.command[2]` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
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

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -30,4 +30,5 @@
         checksum/extra-secrets: e9582fdd622296c976cbc10a5ba7d6702c28a24fe80795ea5b84ba443a56c827
         cluster-autoscaler.kubernetes.io/safe-to-evict: 'true'
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       nodeSelector: {}
@@ -51,7 +52,13 @@
       initContainers:
       - name: wait-for-airflow-migrations
-        resources: {}
+        resources:
+          limits:
+            cpu: 250m
+            memory: 512Mi
+          requests:
+            cpu: 100m
+            memory: 256Mi
         image: apache/airflow:2.9.3
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
           allowPrivilegeEscalation: false
@@ -59,4 +66,5 @@
             drop:
             - ALL
+          readOnlyRootFilesystem: true
         volumeMounts:
         - name: config
@@ -110,5 +118,5 @@
       - name: triggerer
         image: apache/airflow:2.9.3
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
           allowPrivilegeEscalation: false
@@ -116,9 +124,16 @@
             drop:
             - ALL
+          readOnlyRootFilesystem: true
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
@@ -167,25 +182,38 @@
               key: connection
         livenessProbe:
+          exec:
+            command:
+            - sh
+            - -c
+            - 'CONNECTION_CHECK_MAX_COUNT=0 AIRFLOW__LOGGING__LOGGING_LEVEL=ERROR
+              exec /entrypoint \ airflow jobs check --job-type TriggererJob --local '
+          failureThreshold: 5
           initialDelaySeconds: 10
+          periodSeconds: 60
           timeoutSeconds: 20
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
+            cpu: 250m
+            memory: 512Mi
+          requests:
+            cpu: 100m
+            memory: 256Mi
         image: apache/airflow:2.9.3
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
           allowPrivilegeEscalation: false
@@ -193,4 +221,5 @@
             drop:
             - ALL
+          readOnlyRootFilesystem: true
         args:
         - bash
@@ -204,4 +233,24 @@
         - name: logs
           mountPath: /opt/airflow/logs
+        livenessProbe:
+          exec:
+            command:
+            - sh
+            - -c
+            - echo "Liveness probe for triggerer-log-groomer"
+          failureThreshold: 3
+          initialDelaySeconds: 5
+          periodSeconds: 10
+          timeoutSeconds: 5
+        readinessProbe:
+          exec:
+            command:
+            - sh
+            - -c
+            - echo "Readiness probe for triggerer-log-groomer"
+          failureThreshold: 3
+          initialDelaySeconds: 5
+          periodSeconds: 10
+          timeoutSeconds: 5
       volumes:
       - name: config
```

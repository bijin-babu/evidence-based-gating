# case_076 · StatefulSet `my-airflow-triggerer`
*px_large2_baseline_secpatch · proposed repair from px_large2_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container triggerer: securityContext
- container triggerer: resources
- container triggerer: livenessProbe
- container triggerer: readinessProbe
- container triggerer: imagePullPolicy
- container triggerer-log-groomer: resources
- container triggerer-log-groomer: livenessProbe
- container triggerer-log-groomer: imagePullPolicy
- container wait-for-airflow-migrations: resources
- container wait-for-airflow-migrations: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (4):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers[0].volumeMounts.length`
- `$.spec.template.spec.volumes.length`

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
| `$.spec.template.spec.containers[1].resources.limits` | security setting |
| `$.spec.template.spec.containers[1].resources.requests` | security setting |
| `$.spec.template.spec.initContainers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[0].resources.limits` | security setting |
| `$.spec.template.spec.initContainers[0].resources.requests` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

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
@@ -47,11 +48,19 @@
       serviceAccountName: my-airflow-triggerer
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
+            cpu: 250m
+            memory: 256Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
         image: apache/airflow:2.9.3
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
           allowPrivilegeEscalation: false
@@ -110,5 +119,5 @@
       - name: triggerer
         image: apache/airflow:2.9.3
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
           allowPrivilegeEscalation: false
@@ -116,9 +125,16 @@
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
@@ -167,8 +183,4 @@
               key: connection
         livenessProbe:
-          initialDelaySeconds: 10
-          timeoutSeconds: 20
-          failureThreshold: 5
-          periodSeconds: 60
           exec:
             command:
@@ -176,16 +188,31 @@
             - -c
             - 'CONNECTION_CHECK_MAX_COUNT=0 AIRFLOW__LOGGING__LOGGING_LEVEL=ERROR
-              exec /entrypoint \
-
-              airflow jobs check --job-type TriggererJob --local
-
-              '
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
+            - exec /entrypoint airflow health
+          initialDelaySeconds: 10
+          periodSeconds: 30
+          timeoutSeconds: 5
       - name: triggerer-log-groomer
-        resources: {}
+        resources:
+          limits:
+            cpu: 250m
+            memory: 256Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
         image: apache/airflow:2.9.3
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
           allowPrivilegeEscalation: false
@@ -204,4 +231,13 @@
         - name: logs
           mountPath: /opt/airflow/logs
+        livenessProbe:
+          exec:
+            command:
+            - sh
+            - -c
+            - exec /entrypoint airflow health
+          initialDelaySeconds: 10
+          periodSeconds: 30
+          timeoutSeconds: 5
       volumes:
       - name: config
```

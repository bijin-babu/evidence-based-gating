# case_007 · Deployment `my-airflow-webserver`
*px_large_chain_secpatch · proposed repair from px_large_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container webserver: securityContext
- container webserver: resources
- container webserver: imagePullPolicy
- container wait-for-airflow-migrations: securityContext
- container wait-for-airflow-migrations: resources
- container wait-for-airflow-migrations: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (41):** review these by hand if they are needed

- `$.metadata.labels.app.kubernetes.io/component`
- `$.metadata.labels.app.kubernetes.io/instance`
- `$.metadata.labels.app.kubernetes.io/managed-by`
- `$.metadata.labels.app.kubernetes.io/name`
- `$.metadata.labels.app.kubernetes.io/part-of`
- `$.metadata.labels.app.kubernetes.io/version`
- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers[0].env.length`
- `$.spec.template.spec.containers[0].env[0].name`
- `$.spec.template.spec.containers[0].env[0].value`
- `$.spec.template.spec.containers[0].env[0].valueFrom`
- `$.spec.template.spec.containers[0].env[1].name`
- `$.spec.template.spec.containers[0].env[1].value`
- `$.spec.template.spec.containers[0].env[1].valueFrom`
- `$.spec.template.spec.containers[0].env[2].name`
- `$.spec.template.spec.containers[0].env[3].name`
- `$.spec.template.spec.containers[0].env[4].name`
- `$.spec.template.spec.containers[0].env[4].valueFrom.secretKeyRef.key`
- `$.spec.template.spec.containers[0].env[4].valueFrom.secretKeyRef.name`
- `$.spec.template.spec.containers[0].env[5].name`
- `$.spec.template.spec.containers[0].env[5].valueFrom.secretKeyRef.key`
- `$.spec.template.spec.containers[0].env[5].valueFrom.secretKeyRef.name`
- `$.spec.template.spec.containers[0].volumeMounts.length`
- `$.spec.template.spec.initContainers[0].env.length`
- `$.spec.template.spec.initContainers[0].env[0].name`
- `$.spec.template.spec.initContainers[0].env[0].value`
- `$.spec.template.spec.initContainers[0].env[0].valueFrom`
- `$.spec.template.spec.initContainers[0].env[1].name`
- `$.spec.template.spec.initContainers[0].env[1].value`
- `$.spec.template.spec.initContainers[0].env[1].valueFrom`
- `$.spec.template.spec.initContainers[0].env[2].name`
- `$.spec.template.spec.initContainers[0].env[3].name`
- `$.spec.template.spec.initContainers[0].env[4].name`
- `$.spec.template.spec.initContainers[0].env[4].valueFrom.secretKeyRef.key`
- `$.spec.template.spec.initContainers[0].env[4].valueFrom.secretKeyRef.name`
- `$.spec.template.spec.initContainers[0].env[5].name`
- `$.spec.template.spec.initContainers[0].env[5].valueFrom.secretKeyRef.key`
- `$.spec.template.spec.initContainers[0].env[5].valueFrom.secretKeyRef.name`
- `$.spec.template.spec.initContainers[0].volumeMounts.length`
- `$.spec.template.spec.volumes.length`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 10 | 2 |
| kics | 15 | 6 |
| kubescape | 22 | 9 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.initContainers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[0].resources.limits` | security setting |
| `$.spec.template.spec.initContainers[0].resources.requests` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -35,4 +35,5 @@
         checksum/extra-configmaps: e862ea47e13e634cf17d476323784fa27dac20015550c230953b526182f5cac8
         checksum/extra-secrets: e9582fdd622296c976cbc10a5ba7d6702c28a24fe80795ea5b84ba443a56c827
+        seccomp.security.alpha.kubernetes.io/pod: docker/default
     spec:
       serviceAccountName: my-airflow-webserver
@@ -51,11 +52,20 @@
       restartPolicy: Always
       securityContext:
+        fsGroup: 0
+        runAsNonRoot: true
         runAsUser: 50000
-        fsGroup: 0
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
@@ -63,4 +73,7 @@
             drop:
             - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 50000
         volumeMounts:
         - name: config
@@ -114,5 +127,5 @@
       - name: webserver
         image: apache/airflow:2.9.3
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
           allowPrivilegeEscalation: false
@@ -120,9 +133,18 @@
             drop:
             - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 50000
         args:
         - bash
         - -c
         - exec airflow webserver
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 1Gi
+          requests:
+            cpu: 250m
+            memory: 512Mi
         volumeMounts:
         - name: config
```

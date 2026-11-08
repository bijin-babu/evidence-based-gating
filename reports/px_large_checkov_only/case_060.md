# case_060 · CronJob `kyverno-cleanup-cluster-ephemeral-reports`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_clean; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 changed outside security settings: $.spec.jobTemplate.spec.template.metadata<br>P1 container image changed: $.spec.jobTemplate.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 11 | 0 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 11 | checkov 11 | False |
| 1 | 0 | checkov 0 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.jobTemplate.spec.template.metadata` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.jobTemplate.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.jobTemplate.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.jobTemplate.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.jobTemplate.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,6 +2,4 @@
 kind: CronJob
 metadata:
-  name: kyverno-cleanup-cluster-ephemeral-reports
-  namespace: default
   labels:
     app.kubernetes.io/component: cleanup
@@ -11,8 +9,8 @@
     app.kubernetes.io/version: 3.2.6
     helm.sh/chart: kyverno-3.2.6
+  name: kyverno-cleanup-cluster-ephemeral-reports
+  namespace: kyverno
 spec:
-  schedule: '*/10 * * * *'
   concurrencyPolicy: Forbid
-  successfulJobsHistoryLimit: 1
   failedJobsHistoryLimit: 1
   jobTemplate:
@@ -20,12 +18,11 @@
       backoffLimit: 3
       template:
-        metadata: null
+        metadata:
+          annotations:
+            seccomp.security.alpha.kubernetes.io/pod: runtime/default
         spec:
-          serviceAccountName: kyverno-cleanup-jobs
+          automountServiceAccountToken: false
           containers:
-          - name: cleanup
-            image: bitnami/kubectl:1.28.5
-            imagePullPolicy: null
-            command:
+          - command:
             - /bin/bash
             - -c
@@ -35,4 +32,14 @@
               \ delete clusterephemeralreports.reports.kyverno.io -A --all\nelse\n\
               \  echo \"($COUNT) reports found, no clean up needed\"\nfi\n"
+            image: bitnami/kubectl@sha256:<IMAGE_DIGEST>
+            imagePullPolicy: Always
+            name: cleanup
+            resources:
+              requests:
+                cpu: 100m
+                memory: 128Mi
+              limits:
+                cpu: 200m
+                memory: 256Mi
             securityContext:
               allowPrivilegeEscalation: false
@@ -43,5 +50,10 @@
               readOnlyRootFilesystem: true
               runAsNonRoot: true
+              runAsUser: 10001
               seccompProfile:
                 type: RuntimeDefault
           restartPolicy: OnFailure
+          securityContext: {}
+          serviceAccountName: kyverno-cleanup-jobs
+  schedule: '*/10 * * * *'
+  successfulJobsHistoryLimit: 1
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,6 +2,4 @@
 kind: CronJob
 metadata:
-  name: kyverno-cleanup-cluster-ephemeral-reports
-  namespace: default
   labels:
     app.kubernetes.io/component: cleanup
@@ -11,8 +9,8 @@
     app.kubernetes.io/version: 3.2.6
     helm.sh/chart: kyverno-3.2.6
+  name: kyverno-cleanup-cluster-ephemeral-reports
+  namespace: kyverno
 spec:
-  schedule: '*/10 * * * *'
   concurrencyPolicy: Forbid
-  successfulJobsHistoryLimit: 1
   failedJobsHistoryLimit: 1
   jobTemplate:
@@ -20,12 +18,11 @@
       backoffLimit: 3
       template:
-        metadata: null
+        metadata:
+          annotations:
+            seccomp.security.alpha.kubernetes.io/pod: runtime/default
         spec:
-          serviceAccountName: kyverno-cleanup-jobs
+          automountServiceAccountToken: false
           containers:
-          - name: cleanup
-            image: bitnami/kubectl:1.28.5
-            imagePullPolicy: null
-            command:
+          - command:
             - /bin/bash
             - -c
@@ -35,4 +32,14 @@
               \ delete clusterephemeralreports.reports.kyverno.io -A --all\nelse\n\
               \  echo \"($COUNT) reports found, no clean up needed\"\nfi\n"
+            image: bitnami/kubectl@sha256:<IMAGE_DIGEST>
+            imagePullPolicy: Always
+            name: cleanup
+            resources:
+              requests:
+                cpu: 100m
+                memory: 128Mi
+              limits:
+                cpu: 200m
+                memory: 256Mi
             securityContext:
               allowPrivilegeEscalation: false
@@ -43,5 +50,10 @@
               readOnlyRootFilesystem: true
               runAsNonRoot: true
+              runAsUser: 10001
               seccompProfile:
                 type: RuntimeDefault
           restartPolicy: OnFailure
+          securityContext: {}
+          serviceAccountName: kyverno-cleanup-jobs
+  schedule: '*/10 * * * *'
+  successfulJobsHistoryLimit: 1
```
</details>

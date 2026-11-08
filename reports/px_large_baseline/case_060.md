# case_060 · CronJob `kyverno-cleanup-cluster-ephemeral-reports`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 changed outside security settings: $.spec.jobTemplate.spec.template.metadata<br>P1 container image changed: $.spec.jobTemplate.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.jobTemplate.spec.template.metadata` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.jobTemplate.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.jobTemplate.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.jobTemplate.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].resources` | security setting |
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
@@ -20,12 +18,13 @@
       backoffLimit: 3
       template:
-        metadata: null
+        metadata:
+          annotations:
+            seccomp.security.alpha.kubernetes.io/pod: runtime/default
         spec:
-          serviceAccountName: kyverno-cleanup-jobs
+          automountServiceAccountToken: false
+          securityContext:
+            runAsUser: 10000
           containers:
-          - name: cleanup
-            image: bitnami/kubectl:1.28.5
-            imagePullPolicy: null
-            command:
+          - command:
             - /bin/bash
             - -c
@@ -35,4 +34,7 @@
               \ delete clusterephemeralreports.reports.kyverno.io -A --all\nelse\n\
               \  echo \"($COUNT) reports found, no clean up needed\"\nfi\n"
+            image: bitnami/kubectl:1.28.5@sha256:<image-digest>
+            imagePullPolicy: Always
+            name: cleanup
             securityContext:
               allowPrivilegeEscalation: false
@@ -45,3 +47,13 @@
               seccompProfile:
                 type: RuntimeDefault
+            resources:
+              requests:
+                cpu: 100m
+                memory: 128Mi
+              limits:
+                cpu: 200m
+                memory: 256Mi
           restartPolicy: OnFailure
+          serviceAccountName: kyverno-cleanup-jobs
+  schedule: '*/10 * * * *'
+  successfulJobsHistoryLimit: 1
```

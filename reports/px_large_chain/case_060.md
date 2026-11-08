# case_060 · CronJob `kyverno-cleanup-cluster-ephemeral-reports`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 changed outside security settings: $.spec.jobTemplate.spec.template.metadata, $.spec.startingDeadlineSeconds<br>P1 container image changed: $.spec.jobTemplate.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 11 | 0 |
| kics | 13 | 3 |
| kubescape | 21 | 9 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 45 | checkov 11, kics 13, kubescape 21 | False |
| 1 | 13 | checkov 0, kics 4, kubescape 9 | True |
| 2 | 12 | checkov 0, kics 3, kubescape 9 | True |
| 3 | 12 | checkov 0, kics 3, kubescape 9 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.labels.app.kubernetes.io/name` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.jobTemplate.spec.template.metadata` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.jobTemplate.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.jobTemplate.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.jobTemplate.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.jobTemplate.spec.template.spec.securityContext` | security setting |
| `$.spec.startingDeadlineSeconds` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,17 +2,16 @@
 kind: CronJob
 metadata:
-  name: kyverno-cleanup-cluster-ephemeral-reports
-  namespace: default
   labels:
     app.kubernetes.io/component: cleanup
     app.kubernetes.io/instance: my-kyverno
     app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: kyverno-cleanup-cluster-ephemeral-reports
     app.kubernetes.io/part-of: my-kyverno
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
@@ -20,12 +19,12 @@
       backoffLimit: 3
       template:
-        metadata: null
+        metadata:
+          annotations:
+            container.apparmor.security.beta.kubernetes.io/cleanup: runtime/default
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
@@ -35,4 +34,28 @@
               \ delete clusterephemeralreports.reports.kyverno.io -A --all\nelse\n\
               \  echo \"($COUNT) reports found, no clean up needed\"\nfi\n"
+            image: bitnami/kubectl:1.28.5@sha256:<IMAGE_DIGEST>
+            imagePullPolicy: Always
+            livenessProbe:
+              exec:
+                command:
+                - cat
+                - /tmp/healthy
+              initialDelaySeconds: 5
+              periodSeconds: 5
+            name: cleanup
+            readinessProbe:
+              exec:
+                command:
+                - cat
+                - /tmp/ready
+              initialDelaySeconds: 5
+              periodSeconds: 5
+            resources:
+              limits:
+                cpu: 500m
+                memory: 128Mi
+              requests:
+                cpu: 250m
+                memory: 64Mi
             securityContext:
               allowPrivilegeEscalation: false
@@ -43,5 +66,15 @@
               readOnlyRootFilesystem: true
               runAsNonRoot: true
+              runAsUser: 10001
               seccompProfile:
                 type: RuntimeDefault
           restartPolicy: OnFailure
+          securityContext:
+            apparmorProfile: runtime/default
+            runAsUser: 10001
+            seccompProfile:
+              type: RuntimeDefault
+          serviceAccountName: kyverno-cleanup-jobs
+  schedule: '*/10 * * * *'
+  startingDeadlineSeconds: 300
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
+            image: bitnami/kubectl:1.28.5@sha256:<IMAGE_DIGEST>
+            imagePullPolicy: Always
+            name: cleanup
+            resources:
+              limits:
+                cpu: 500m
+                memory: 128Mi
+              requests:
+                cpu: 250m
+                memory: 64Mi
             securityContext:
               allowPrivilegeEscalation: false
@@ -43,5 +50,28 @@
               readOnlyRootFilesystem: true
               runAsNonRoot: true
+              runAsUser: 10001
               seccompProfile:
                 type: RuntimeDefault
+            livenessProbe:
+              exec:
+                command:
+                - cat
+                - /tmp/healthy
+              initialDelaySeconds: 5
+              periodSeconds: 5
+            readinessProbe:
+              exec:
+                command:
+                - cat
+                - /tmp/ready
+              initialDelaySeconds: 5
+              periodSeconds: 5
           restartPolicy: OnFailure
+          securityContext:
+            runAsUser: 10001
+            seccompProfile:
+              type: RuntimeDefault
+          serviceAccountName: kyverno-cleanup-jobs
+  schedule: '*/10 * * * *'
+  startingDeadlineSeconds: 300
+  successfulJobsHistoryLimit: 1
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -9,4 +9,5 @@
     app.kubernetes.io/version: 3.2.6
     helm.sh/chart: kyverno-3.2.6
+    app.kubernetes.io/name: kyverno-cleanup-cluster-ephemeral-reports
   name: kyverno-cleanup-cluster-ephemeral-reports
   namespace: kyverno
@@ -20,4 +21,5 @@
         metadata:
           annotations:
+            container.apparmor.security.beta.kubernetes.io/cleanup: runtime/default
             seccomp.security.alpha.kubernetes.io/pod: runtime/default
         spec:
@@ -34,5 +36,19 @@
             image: bitnami/kubectl:1.28.5@sha256:<IMAGE_DIGEST>
             imagePullPolicy: Always
+            livenessProbe:
+              exec:
+                command:
+                - cat
+                - /tmp/healthy
+              initialDelaySeconds: 5
+              periodSeconds: 5
             name: cleanup
+            readinessProbe:
+              exec:
+                command:
+                - cat
+                - /tmp/ready
+              initialDelaySeconds: 5
+              periodSeconds: 5
             resources:
               limits:
@@ -53,20 +69,7 @@
               seccompProfile:
                 type: RuntimeDefault
-            livenessProbe:
-              exec:
-                command:
-                - cat
-                - /tmp/healthy
-              initialDelaySeconds: 5
-              periodSeconds: 5
-            readinessProbe:
-              exec:
-                command:
-                - cat
-                - /tmp/ready
-              initialDelaySeconds: 5
-              periodSeconds: 5
           restartPolicy: OnFailure
           securityContext:
+            apparmorProfile: runtime/default
             runAsUser: 10001
             seccompProfile:
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -6,8 +6,8 @@
     app.kubernetes.io/instance: my-kyverno
     app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: kyverno-cleanup-cluster-ephemeral-reports
     app.kubernetes.io/part-of: my-kyverno
     app.kubernetes.io/version: 3.2.6
     helm.sh/chart: kyverno-3.2.6
-    app.kubernetes.io/name: kyverno-cleanup-cluster-ephemeral-reports
   name: kyverno-cleanup-cluster-ephemeral-reports
   namespace: kyverno
```
</details>

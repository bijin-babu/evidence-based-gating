# case_031 · Job `my-cockroachdb-self-signer-cleaner`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 changed outside security settings: $.spec.template.metadata.name<br>P1 container command/args changed: $.spec.template.spec.containers[0].args[1]<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 11 | 1 |
| kics | 14 | 4 |
| kubescape | 20 | 9 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 45 | checkov 11, kics 14, kubescape 20 | False |
| 1 | 14 | checkov 1, kics 4, kubescape 9 | True |
| 2 | 14 | checkov 1, kics 4, kubescape 9 | True |
| 3 | 14 | checkov 1, kics 4, kubescape 9 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].args[1]` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,43 +2,42 @@
 kind: Job
 metadata:
-  name: my-cockroachdb-self-signer-cleaner
-  namespace: default
   annotations:
     helm.sh/hook: pre-delete
     helm.sh/hook-delete-policy: hook-succeeded,hook-failed
   labels:
-    helm.sh/chart: cockroachdb-14.0.1
-    app.kubernetes.io/name: cockroachdb
     app.kubernetes.io/instance: my-cockroachdb
     app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: cockroachdb
+    helm.sh/chart: cockroachdb-14.0.1
+  name: my-cockroachdb-self-signer-cleaner
+  namespace: cockroachdb
 spec:
   backoffLimit: 1
   template:
     metadata:
-      name: my-cockroachdb-self-signer-cleaner
       labels:
-        helm.sh/chart: cockroachdb-14.0.1
-        app.kubernetes.io/name: cockroachdb
         app.kubernetes.io/instance: my-cockroachdb
         app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: cockroachdb
+        helm.sh/chart: cockroachdb-14.0.1
     spec:
-      securityContext:
-        seccompProfile:
-          type: RuntimeDefault
-        runAsGroup: 1000
-        runAsUser: 1000
-        fsGroup: 1000
-        runAsNonRoot: true
-      restartPolicy: Never
+      automountServiceAccountToken: false
       containers:
-      - name: cleaner
-        image: gcr.io/cockroachlabs-helm-charts/cockroach-self-signer-cert:1.5
-        imagePullPolicy: IfNotPresent
-        args:
+      - args:
         - cleanup
-        - --namespace=default
+        - --namespace=cockroachdb
         env:
         - name: STATEFULSET_NAME
           value: my-cockroachdb
+        image: gcr.io/cockroachlabs-helm-charts/cockroach-self-signer-cert@sha256:<digest>
+        imagePullPolicy: Always
+        name: cleaner
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -46,3 +45,12 @@
             drop:
             - ALL
+          readOnlyRootFilesystem: true
+      restartPolicy: Never
+      securityContext:
+        fsGroup: 1000
+        runAsGroup: 1000
+        runAsNonRoot: true
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccountName: my-cockroachdb-rotate-self-signer
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,43 +2,35 @@
 kind: Job
 metadata:
-  name: my-cockroachdb-self-signer-cleaner
-  namespace: default
   annotations:
     helm.sh/hook: pre-delete
     helm.sh/hook-delete-policy: hook-succeeded,hook-failed
   labels:
-    helm.sh/chart: cockroachdb-14.0.1
-    app.kubernetes.io/name: cockroachdb
     app.kubernetes.io/instance: my-cockroachdb
     app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: cockroachdb
+    helm.sh/chart: cockroachdb-14.0.1
+  name: my-cockroachdb-self-signer-cleaner
+  namespace: cockroachdb
 spec:
   backoffLimit: 1
   template:
     metadata:
-      name: my-cockroachdb-self-signer-cleaner
       labels:
-        helm.sh/chart: cockroachdb-14.0.1
-        app.kubernetes.io/name: cockroachdb
         app.kubernetes.io/instance: my-cockroachdb
         app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: cockroachdb
+        helm.sh/chart: cockroachdb-14.0.1
+      name: my-cockroachdb-self-signer-cleaner
     spec:
-      securityContext:
-        seccompProfile:
-          type: RuntimeDefault
-        runAsGroup: 1000
-        runAsUser: 1000
-        fsGroup: 1000
-        runAsNonRoot: true
-      restartPolicy: Never
       containers:
-      - name: cleaner
-        image: gcr.io/cockroachlabs-helm-charts/cockroach-self-signer-cert:1.5
-        imagePullPolicy: IfNotPresent
-        args:
+      - args:
         - cleanup
-        - --namespace=default
+        - --namespace=cockroachdb
         env:
         - name: STATEFULSET_NAME
           value: my-cockroachdb
+        image: gcr.io/cockroachlabs-helm-charts/cockroach-self-signer-cert@sha256:<digest>
+        imagePullPolicy: Always
+        name: cleaner
         securityContext:
           allowPrivilegeEscalation: false
@@ -46,3 +38,20 @@
             drop:
             - ALL
+          readOnlyRootFilesystem: true
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
+      restartPolicy: Never
+      securityContext:
+        fsGroup: 1000
+        runAsGroup: 1000
+        runAsNonRoot: true
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccountName: my-cockroachdb-rotate-self-signer
+      automountServiceAccountToken: false
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -21,6 +21,6 @@
         app.kubernetes.io/name: cockroachdb
         helm.sh/chart: cockroachdb-14.0.1
-      name: my-cockroachdb-self-signer-cleaner
     spec:
+      automountServiceAccountToken: false
       containers:
       - args:
@@ -33,10 +33,4 @@
         imagePullPolicy: Always
         name: cleaner
-        securityContext:
-          allowPrivilegeEscalation: false
-          capabilities:
-            drop:
-            - ALL
-          readOnlyRootFilesystem: true
         resources:
           limits:
@@ -46,4 +40,10 @@
             cpu: 250m
             memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
       restartPolicy: Never
       securityContext:
@@ -55,3 +55,2 @@
           type: RuntimeDefault
       serviceAccountName: my-cockroachdb-rotate-self-signer
-      automountServiceAccountToken: false
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>

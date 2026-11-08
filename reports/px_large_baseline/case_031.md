# case_031 · Job `my-cockroachdb-self-signer-cleaner`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,38 +2,27 @@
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
+  namespace: my-namespace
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
         - --namespace=default
@@ -41,4 +30,7 @@
         - name: STATEFULSET_NAME
           value: my-cockroachdb
+        image: gcr.io/cockroachlabs-helm-charts/cockroach-self-signer-cert@sha256:<digest>
+        imagePullPolicy: Always
+        name: cleaner
         securityContext:
           allowPrivilegeEscalation: false
@@ -46,3 +38,22 @@
             drop:
             - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+        resources:
+          requests:
+            cpu: 100m
+            memory: 128Mi
+          limits:
+            cpu: 200m
+            memory: 256Mi
+      restartPolicy: Never
+      securityContext:
+        fsGroup: 1000
+        runAsGroup: 1000
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+      automountServiceAccountToken: false
       serviceAccountName: my-cockroachdb-rotate-self-signer
```

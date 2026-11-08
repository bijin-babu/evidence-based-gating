# case_111 · Job `my-okteto-telemetry-post-install`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,15 +2,16 @@
 kind: Job
 metadata:
-  name: my-okteto-telemetry-post-install
-  labels:
-    app.kubernetes.io/component: telemetry
-    app.kubernetes.io/part-of: okteto
-    app.kubernetes.io/name: my-okteto-telemetry-post-install
-    helm.sh/chart: okteto-1.24.2
-    app.kubernetes.io/instance: my-okteto
-    app.kubernetes.io/managed-by: Helm
   annotations:
     helm.sh/hook: post-install,post-upgrade
     helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded
+  labels:
+    app.kubernetes.io/component: telemetry
+    app.kubernetes.io/instance: my-okteto
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: my-okteto-telemetry-post-install
+    app.kubernetes.io/part-of: okteto
+    helm.sh/chart: okteto-1.24.2
+  name: my-okteto-telemetry-post-install
+  namespace: my-namespace
 spec:
   template:
@@ -18,7 +19,7 @@
       labels:
         app.kubernetes.io/component: telemetry
-        app.kubernetes.io/part-of: okteto
         app.kubernetes.io/instance: my-okteto
         app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/part-of: okteto
     spec:
       affinity:
@@ -30,14 +31,6 @@
                 operator: DoesNotExist
             weight: 50
-      serviceAccountName: my-okteto
-      priorityClassName: null
-      tolerations: null
-      nodeSelector: null
-      restartPolicy: Never
       containers:
-      - name: telemetry
-        image: okteto/backend:143246320
-        imagePullPolicy: IfNotPresent
-        args:
+      - args:
         - telemetry
         envFrom:
@@ -49,6 +42,31 @@
             name: okteto-cloud-secret
             optional: true
+        image: okteto/backend@sha256:143246320
+        imagePullPolicy: Always
+        name: telemetry
         resources:
           requests:
             cpu: 10m
             memory: 100Mi
+          limits:
+            cpu: 50m
+            memory: 200Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
+          capabilities:
+            drop:
+            - ALL
+      nodeSelector: null
+      priorityClassName: null
+      restartPolicy: Never
+      serviceAccountName: my-okteto
+      tolerations: null
+      automountServiceAccountToken: false
+      securityContext:
+        runAsUser: 1000
+        runAsNonRoot: true
+        seccompProfile:
+          type: RuntimeDefault
```

# case_119 · Job `my-vpa-admission-certgen-patch`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,34 +2,31 @@
 kind: Job
 metadata:
-  name: my-vpa-admission-certgen-patch
   annotations:
     helm.sh/hook: post-install,post-upgrade
     helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
   labels:
     app.kubernetes.io/component: admission-certgen
+    app.kubernetes.io/instance: my-vpa
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: vpa
+    app.kubernetes.io/version: 1.0.0
     helm.sh/chart: vpa-4.5.0
-    app.kubernetes.io/name: vpa
-    app.kubernetes.io/instance: my-vpa
-    app.kubernetes.io/version: 1.0.0
-    app.kubernetes.io/managed-by: Helm
+  name: my-vpa-admission-certgen-patch
+  namespace: my-namespace
 spec:
-  ttlSecondsAfterFinished: 300
   template:
     metadata:
-      name: my-vpa-admission-certgen-patch
       labels:
         app.kubernetes.io/component: admission-certgen
+        app.kubernetes.io/instance: my-vpa
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: vpa
+        app.kubernetes.io/version: 1.0.0
         helm.sh/chart: vpa-4.5.0
-        app.kubernetes.io/name: vpa
-        app.kubernetes.io/instance: my-vpa
-        app.kubernetes.io/version: 1.0.0
-        app.kubernetes.io/managed-by: Helm
+      name: my-vpa-admission-certgen-patch
     spec:
-      restartPolicy: OnFailure
-      serviceAccountName: my-vpa-admission-certgen
       containers:
-      - name: patch
-        image: registry.k8s.io/ingress-nginx/kube-webhook-certgen:v20230312-helm-chart-4.5.2-28-g66a760794
-        args:
+      - args:
         - patch
         - --webhook-name=my-vpa-webhook-config
@@ -38,3 +35,25 @@
         - --patch-validating=false
         - --log-level=debug
-        resources: {}
+        image: registry.k8s.io/ingress-nginx/kube-webhook-certgen@sha256:<IMAGE_DIGEST>
+        name: patch
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
+      restartPolicy: OnFailure
+      serviceAccountName: my-vpa-admission-certgen
+      securityContext:
+        runAsUser: 1000
+        runAsNonRoot: true
+        seccompProfile:
+          type: RuntimeDefault
+      automountServiceAccountToken: false
+  ttlSecondsAfterFinished: 300
```

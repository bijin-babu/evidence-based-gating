# case_110 · Job `my-ingress-nginx-admission-patch`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,35 +2,32 @@
 kind: Job
 metadata:
-  name: my-ingress-nginx-admission-patch
-  namespace: default
   annotations:
     helm.sh/hook: post-install,post-upgrade
     helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded
   labels:
+    app.kubernetes.io/component: admission-webhook
+    app.kubernetes.io/instance: my-ingress-nginx
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: ingress-nginx
+    app.kubernetes.io/part-of: ingress-nginx
+    app.kubernetes.io/version: 1.11.2
     helm.sh/chart: ingress-nginx-4.11.2
-    app.kubernetes.io/name: ingress-nginx
-    app.kubernetes.io/instance: my-ingress-nginx
-    app.kubernetes.io/version: 1.11.2
-    app.kubernetes.io/part-of: ingress-nginx
-    app.kubernetes.io/managed-by: Helm
-    app.kubernetes.io/component: admission-webhook
+  name: my-ingress-nginx-admission-patch
+  namespace: ingress-nginx
 spec:
   template:
     metadata:
+      labels:
+        app.kubernetes.io/component: admission-webhook
+        app.kubernetes.io/instance: my-ingress-nginx
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: ingress-nginx
+        app.kubernetes.io/part-of: ingress-nginx
+        app.kubernetes.io/version: 1.11.2
+        helm.sh/chart: ingress-nginx-4.11.2
       name: my-ingress-nginx-admission-patch
-      labels:
-        helm.sh/chart: ingress-nginx-4.11.2
-        app.kubernetes.io/name: ingress-nginx
-        app.kubernetes.io/instance: my-ingress-nginx
-        app.kubernetes.io/version: 1.11.2
-        app.kubernetes.io/part-of: ingress-nginx
-        app.kubernetes.io/managed-by: Helm
-        app.kubernetes.io/component: admission-webhook
     spec:
       containers:
-      - name: patch
-        image: registry.k8s.io/ingress-nginx/kube-webhook-certgen:v1.4.3@sha256:a320a50cc91bd15fd2d6fa6de58bd98c1bd64b9a6f926ce23a600d87043455a3
-        imagePullPolicy: IfNotPresent
-        args:
+      - args:
         - patch
         - --webhook-name=my-ingress-nginx-admission
@@ -44,4 +41,7 @@
             fieldRef:
               fieldPath: metadata.namespace
+        image: registry.k8s.io/ingress-nginx/kube-webhook-certgen:v1.4.3@sha256:a320a50cc91bd15fd2d6fa6de58bd98c1bd64b9a6f926ce23a600d87043455a3
+        imagePullPolicy: IfNotPresent
+        name: patch
         securityContext:
           allowPrivilegeEscalation: false
@@ -54,6 +54,18 @@
           seccompProfile:
             type: RuntimeDefault
+        resources:
+          requests:
+            memory: 64Mi
+            cpu: 250m
+          limits:
+            memory: 128Mi
+            cpu: 500m
+      nodeSelector:
+        kubernetes.io/os: linux
       restartPolicy: OnFailure
       serviceAccountName: my-ingress-nginx-admission
-      nodeSelector:
-        kubernetes.io/os: linux
+      securityContext:
+        runAsUser: 65532
+        runAsNonRoot: true
+        runAsGroup: 65532
+      automountServiceAccountToken: false
```

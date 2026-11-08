# case_110 · Job `my-ingress-nginx-admission-patch`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 8 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 8 | checkov 8 | False |
| 1 | 1 | checkov 1 | True |
| 2 | 1 | checkov 1 | False |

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
@@ -2,35 +2,33 @@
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
+  namespace: my-namespace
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
+      automountServiceAccountToken: false
       containers:
-      - name: patch
-        image: registry.k8s.io/ingress-nginx/kube-webhook-certgen:v1.4.3@sha256:a320a50cc91bd15fd2d6fa6de58bd98c1bd64b9a6f926ce23a600d87043455a3
-        imagePullPolicy: IfNotPresent
-        args:
+      - args:
         - patch
         - --webhook-name=my-ingress-nginx-admission
@@ -44,4 +42,14 @@
             fieldRef:
               fieldPath: metadata.namespace
+        image: registry.k8s.io/ingress-nginx/kube-webhook-certgen:v1.4.3@sha256:a320a50cc91bd15fd2d6fa6de58bd98c1bd64b9a6f926ce23a600d87043455a3
+        imagePullPolicy: IfNotPresent
+        name: patch
+        resources:
+          limits:
+            cpu: 500m
+            memory: 256Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -54,6 +62,11 @@
           seccompProfile:
             type: RuntimeDefault
-      restartPolicy: OnFailure
-      serviceAccountName: my-ingress-nginx-admission
       nodeSelector:
         kubernetes.io/os: linux
+      restartPolicy: OnFailure
+      securityContext:
+        fsGroup: 65532
+        runAsGroup: 65532
+        runAsNonRoot: true
+        runAsUser: 65532
+      serviceAccountName: my-ingress-nginx-admission
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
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
+  namespace: my-namespace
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
@@ -54,6 +54,19 @@
           seccompProfile:
             type: RuntimeDefault
+        resources:
+          requests:
+            cpu: 100m
+            memory: 128Mi
+          limits:
+            cpu: 500m
+            memory: 256Mi
+      nodeSelector:
+        kubernetes.io/os: linux
       restartPolicy: OnFailure
       serviceAccountName: my-ingress-nginx-admission
-      nodeSelector:
-        kubernetes.io/os: linux
+      automountServiceAccountToken: false
+      securityContext:
+        runAsUser: 65532
+        runAsGroup: 65532
+        runAsNonRoot: true
+        fsGroup: 65532
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -28,4 +28,5 @@
       name: my-ingress-nginx-admission-patch
     spec:
+      automountServiceAccountToken: false
       containers:
       - args:
@@ -44,4 +45,11 @@
         imagePullPolicy: IfNotPresent
         name: patch
+        resources:
+          limits:
+            cpu: 500m
+            memory: 256Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -54,19 +62,11 @@
           seccompProfile:
             type: RuntimeDefault
-        resources:
-          requests:
-            cpu: 100m
-            memory: 128Mi
-          limits:
-            cpu: 500m
-            memory: 256Mi
       nodeSelector:
         kubernetes.io/os: linux
       restartPolicy: OnFailure
-      serviceAccountName: my-ingress-nginx-admission
-      automountServiceAccountToken: false
       securityContext:
-        runAsUser: 65532
+        fsGroup: 65532
         runAsGroup: 65532
         runAsNonRoot: true
-        fsGroup: 65532
+        runAsUser: 65532
+      serviceAccountName: my-ingress-nginx-admission
```
</details>

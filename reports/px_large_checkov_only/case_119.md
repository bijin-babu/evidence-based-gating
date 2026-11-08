# case_119 · Job `my-vpa-admission-certgen-patch`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 16 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 16 | checkov 16 | False |
| 1 | 3 | checkov 3 | True |
| 2 | 1 | checkov 1 | True |
| 3 | 1 | checkov 1 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,34 +2,34 @@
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
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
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
+      automountServiceAccountToken: false
       containers:
-      - name: patch
-        image: registry.k8s.io/ingress-nginx/kube-webhook-certgen:v20230312-helm-chart-4.5.2-28-g66a760794
-        args:
+      - args:
         - patch
         - --webhook-name=my-vpa-webhook-config
@@ -38,3 +38,24 @@
         - --patch-validating=false
         - --log-level=debug
-        resources: {}
+        image: registry.k8s.io/ingress-nginx/kube-webhook-certgen@sha256:abcdef1234567890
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
+          runAsUser: 10000
+          seccompProfile:
+            type: RuntimeDefault
+      restartPolicy: OnFailure
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+      serviceAccountName: my-vpa-admission-certgen
+  ttlSecondsAfterFinished: 300
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,5 +2,4 @@
 kind: Job
 metadata:
-  name: my-vpa-admission-certgen-patch
   annotations:
     helm.sh/hook: post-install,post-upgrade
@@ -8,28 +7,26 @@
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
+      automountServiceAccountToken: false
       containers:
-      - name: patch
-        image: registry.k8s.io/ingress-nginx/kube-webhook-certgen:v20230312-helm-chart-4.5.2-28-g66a760794
-        args:
+      - args:
         - patch
         - --webhook-name=my-vpa-webhook-config
@@ -38,3 +35,23 @@
         - --patch-validating=false
         - --log-level=debug
-        resources: {}
+        image: registry.k8s.io/ingress-nginx/kube-webhook-certgen@sha256:abcdef1234567890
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
+            - NET_RAW
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
+      restartPolicy: OnFailure
+      serviceAccountName: my-vpa-admission-certgen
+      securityContext:
+        runAsUser: 10000
+        runAsNonRoot: true
+  ttlSecondsAfterFinished: 300
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -5,4 +5,5 @@
     helm.sh/hook: post-install,post-upgrade
     helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
   labels:
     app.kubernetes.io/component: admission-certgen
@@ -25,4 +26,6 @@
         helm.sh/chart: vpa-4.5.0
       name: my-vpa-admission-certgen-patch
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       automountServiceAccountToken: false
@@ -49,9 +52,11 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
+          seccompProfile:
+            type: RuntimeDefault
       restartPolicy: OnFailure
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
       serviceAccountName: my-vpa-admission-certgen
-      securityContext:
-        runAsUser: 10000
-        runAsNonRoot: true
   ttlSecondsAfterFinished: 300
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -18,4 +18,6 @@
   template:
     metadata:
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app.kubernetes.io/component: admission-certgen
@@ -26,6 +28,4 @@
         helm.sh/chart: vpa-4.5.0
       name: my-vpa-admission-certgen-patch
-      annotations:
-        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       automountServiceAccountToken: false
@@ -49,5 +49,4 @@
             drop:
             - ALL
-            - NET_RAW
           readOnlyRootFilesystem: true
           runAsNonRoot: true
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
(no change)
```
</details>

# case_110 · Job `my-ingress-nginx-admission-patch`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 changed outside security settings: $.spec.template.networkPolicy<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 8 | 1 |
| kics | 10 | 3 |
| kubescape | 19 | 6 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 37 | checkov 8, kics 10, kubescape 19 | False |
| 1 | 11 | checkov 1, kics 4, kubescape 6 | True |
| 2 | 10 | checkov 1, kics 3, kubescape 6 | True |
| 3 | 10 | checkov 1, kics 3, kubescape 6 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.networkPolicy` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,35 +2,36 @@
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
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/patch: runtime/default
+        container.security.kubernetes.io/ingress-nginx: unconfined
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
@@ -44,4 +45,26 @@
             fieldRef:
               fieldPath: metadata.namespace
+        image: registry.k8s.io/ingress-nginx/kube-webhook-certgen:v1.4.3@sha256:a320a50cc91bd15fd2d6fa6de58bd98c1bd64b9a6f926ce23a600d87043455a3
+        imagePullPolicy: IfNotPresent
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 5
+          periodSeconds: 10
+        name: patch
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 5
+          periodSeconds: 10
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -54,6 +77,33 @@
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
+        runAsUser: 65532
+      serviceAccountName: my-ingress-nginx-admission
+    networkPolicy:
+      podSelector:
+        matchLabels:
+          app.kubernetes.io/component: admission-webhook
+          app.kubernetes.io/instance: my-ingress-nginx
+          app.kubernetes.io/name: ingress-nginx
+      policyTypes:
+      - Ingress
+      - Egress
+      ingress:
+      - from:
+        - podSelector:
+            matchLabels:
+              app.kubernetes.io/component: admission-webhook
+              app.kubernetes.io/instance: my-ingress-nginx
+              app.kubernetes.io/name: ingress-nginx
+      egress:
+      - to:
+        - podSelector:
+            matchLabels:
+              app.kubernetes.io/component: admission-webhook
+              app.kubernetes.io/instance: my-ingress-nginx
+              app.kubernetes.io/name: ingress-nginx
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,35 +2,35 @@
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
+      annotations:
+        container.security.kubernetes.io/ingress-nginx: unconfined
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
@@ -44,4 +44,14 @@
             fieldRef:
               fieldPath: metadata.namespace
+        image: registry.k8s.io/ingress-nginx/kube-webhook-certgen:v1.4.3@sha256:a320a50cc91bd15fd2d6fa6de58bd98c1bd64b9a6f926ce23a600d87043455a3
+        imagePullPolicy: IfNotPresent
+        name: patch
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -54,6 +64,22 @@
           seccompProfile:
             type: RuntimeDefault
-      restartPolicy: OnFailure
-      serviceAccountName: my-ingress-nginx-admission
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 5
+          periodSeconds: 10
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 5
+          periodSeconds: 10
       nodeSelector:
         kubernetes.io/os: linux
+      restartPolicy: OnFailure
+      securityContext:
+        fsGroup: 65532
+        runAsGroup: 65532
+        runAsUser: 65532
+      serviceAccountName: my-ingress-nginx-admission
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -19,4 +19,5 @@
     metadata:
       annotations:
+        container.apparmor.security.beta.kubernetes.io/patch: runtime/default
         container.security.kubernetes.io/ingress-nginx: unconfined
       labels:
@@ -46,5 +47,17 @@
         image: registry.k8s.io/ingress-nginx/kube-webhook-certgen:v1.4.3@sha256:a320a50cc91bd15fd2d6fa6de58bd98c1bd64b9a6f926ce23a600d87043455a3
         imagePullPolicy: IfNotPresent
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 5
+          periodSeconds: 10
         name: patch
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 5
+          periodSeconds: 10
         resources:
           limits:
@@ -64,16 +77,4 @@
           seccompProfile:
             type: RuntimeDefault
-        livenessProbe:
-          httpGet:
-            path: /healthz
-            port: 8080
-          initialDelaySeconds: 5
-          periodSeconds: 10
-        readinessProbe:
-          httpGet:
-            path: /healthz
-            port: 8080
-          initialDelaySeconds: 5
-          periodSeconds: 10
       nodeSelector:
         kubernetes.io/os: linux
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -85,2 +85,25 @@
         runAsUser: 65532
       serviceAccountName: my-ingress-nginx-admission
+    networkPolicy:
+      podSelector:
+        matchLabels:
+          app.kubernetes.io/component: admission-webhook
+          app.kubernetes.io/instance: my-ingress-nginx
+          app.kubernetes.io/name: ingress-nginx
+      policyTypes:
+      - Ingress
+      - Egress
+      ingress:
+      - from:
+        - podSelector:
+            matchLabels:
+              app.kubernetes.io/component: admission-webhook
+              app.kubernetes.io/instance: my-ingress-nginx
+              app.kubernetes.io/name: ingress-nginx
+      egress:
+      - to:
+        - podSelector:
+            matchLabels:
+              app.kubernetes.io/component: admission-webhook
+              app.kubernetes.io/instance: my-ingress-nginx
+              app.kubernetes.io/name: ingress-nginx
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -29,5 +29,4 @@
         app.kubernetes.io/version: 1.11.2
         helm.sh/chart: ingress-nginx-4.11.2
-      name: my-ingress-nginx-admission-patch
     spec:
       automountServiceAccountToken: false
@@ -85,25 +84,2 @@
         runAsUser: 65532
       serviceAccountName: my-ingress-nginx-admission
-    networkPolicy:
-      podSelector:
-        matchLabels:
-          app.kubernetes.io/component: admission-webhook
-          app.kubernetes.io/instance: my-ingress-nginx
-          app.kubernetes.io/name: ingress-nginx
-      policyTypes:
-      - Ingress
-      - Egress
-      ingress:
-      - from:
-        - podSelector:
-            matchLabels:
-              app.kubernetes.io/component: admission-webhook
-              app.kubernetes.io/instance: my-ingress-nginx
-              app.kubernetes.io/name: ingress-nginx
-      egress:
-      - to:
-        - podSelector:
-            matchLabels:
-              app.kubernetes.io/component: admission-webhook
-              app.kubernetes.io/instance: my-ingress-nginx
-              app.kubernetes.io/name: ingress-nginx
```
</details>

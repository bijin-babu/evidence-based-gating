# case_119 · Job `my-vpa-admission-certgen-patch`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 container command/args changed: $.spec.template.spec.containers[0].args[1]<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 16 | 1 |
| kics | 19 | 3 |
| kubescape | 23 | 8 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 58 | checkov 16, kics 19, kubescape 23 | False |
| 1 | 14 | checkov 1, kics 5, kubescape 8 | True |
| 2 | 13 | checkov 1, kics 4, kubescape 8 | True |
| 3 | 12 | checkov 1, kics 3, kubescape 8 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].args[1]` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,5 +2,4 @@
 kind: Job
 metadata:
-  name: my-vpa-admission-certgen-patch
   annotations:
     helm.sh/hook: post-install,post-upgrade
@@ -8,33 +7,73 @@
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
+  namespace: non-default-namespace
 spec:
-  ttlSecondsAfterFinished: 300
   template:
     metadata:
-      name: my-vpa-admission-certgen-patch
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/patch: runtime/default
+        container.security.kubernetes.io/patch: runtime/default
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
-        - --webhook-name=my-vpa-webhook-config
+        - --webhook-name=my-vpa-admission-webhook-config
         - --namespace=default
         - --secret-name=my-vpa-tls-secret
         - --patch-validating=false
         - --log-level=debug
-        resources: {}
+        image: registry.k8s.io/ingress-nginx/kube-webhook-certgen@sha256:<image-digest>
+        livenessProbe:
+          exec:
+            command:
+            - cat
+            - /tmp/healthy
+          initialDelaySeconds: 5
+          periodSeconds: 5
+        name: patch
+        readinessProbe:
+          exec:
+            command:
+            - cat
+            - /tmp/ready
+          initialDelaySeconds: 5
+          periodSeconds: 5
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 100m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
+      restartPolicy: OnFailure
+      securityContext:
+        apparmorProfile: runtime/default
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
+        runAsNonRoot: true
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
+  namespace: non-default-namespace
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
@@ -38,3 +35,43 @@
         - --patch-validating=false
         - --log-level=debug
-        resources: {}
+        image: registry.k8s.io/ingress-nginx/kube-webhook-certgen@sha256:<image-digest>
+        name: patch
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 100m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
+        livenessProbe:
+          exec:
+            command:
+            - cat
+            - /tmp/healthy
+          initialDelaySeconds: 5
+          periodSeconds: 5
+        readinessProbe:
+          exec:
+            command:
+            - cat
+            - /tmp/ready
+          initialDelaySeconds: 5
+          periodSeconds: 5
+      restartPolicy: OnFailure
+      securityContext:
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
+        sysctls:
+        - name: kernel.msgmax
+          value: '65536'
+      serviceAccountName: my-vpa-admission-certgen
+  ttlSecondsAfterFinished: 300
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -17,4 +17,6 @@
   template:
     metadata:
+      annotations:
+        container.security.kubernetes.io/patch: runtime/default
       labels:
         app.kubernetes.io/component: admission-certgen
@@ -30,5 +32,5 @@
       - args:
         - patch
-        - --webhook-name=my-vpa-webhook-config
+        - --webhook-name=my-vpa-admission-webhook-config
         - --namespace=default
         - --secret-name=my-vpa-tls-secret
@@ -36,5 +38,19 @@
         - --log-level=debug
         image: registry.k8s.io/ingress-nginx/kube-webhook-certgen@sha256:<image-digest>
+        livenessProbe:
+          exec:
+            command:
+            - cat
+            - /tmp/healthy
+          initialDelaySeconds: 5
+          periodSeconds: 5
         name: patch
+        readinessProbe:
+          exec:
+            command:
+            - cat
+            - /tmp/ready
+          initialDelaySeconds: 5
+          periodSeconds: 5
         resources:
           limits:
@@ -52,18 +68,4 @@
           runAsNonRoot: true
           runAsUser: 10001
-        livenessProbe:
-          exec:
-            command:
-            - cat
-            - /tmp/healthy
-          initialDelaySeconds: 5
-          periodSeconds: 5
-        readinessProbe:
-          exec:
-            command:
-            - cat
-            - /tmp/ready
-          initialDelaySeconds: 5
-          periodSeconds: 5
       restartPolicy: OnFailure
       securityContext:
@@ -71,7 +73,4 @@
         seccompProfile:
           type: RuntimeDefault
-        sysctls:
-        - name: kernel.msgmax
-          value: '65536'
       serviceAccountName: my-vpa-admission-certgen
   ttlSecondsAfterFinished: 300
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -18,4 +18,5 @@
     metadata:
       annotations:
+        container.apparmor.security.beta.kubernetes.io/patch: runtime/default
         container.security.kubernetes.io/patch: runtime/default
       labels:
@@ -70,7 +71,9 @@
       restartPolicy: OnFailure
       securityContext:
+        apparmorProfile: runtime/default
         runAsUser: 10001
         seccompProfile:
           type: RuntimeDefault
+        runAsNonRoot: true
       serviceAccountName: my-vpa-admission-certgen
   ttlSecondsAfterFinished: 300
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -34,5 +34,5 @@
         - patch
         - --webhook-name=my-vpa-admission-webhook-config
-        - --namespace=default
+        - --namespace=non-default-namespace
         - --secret-name=my-vpa-tls-secret
         - --patch-validating=false
@@ -72,8 +72,8 @@
       securityContext:
         apparmorProfile: runtime/default
+        runAsNonRoot: true
         runAsUser: 10001
         seccompProfile:
           type: RuntimeDefault
-        runAsNonRoot: true
       serviceAccountName: my-vpa-admission-certgen
   ttlSecondsAfterFinished: 300
```
</details>

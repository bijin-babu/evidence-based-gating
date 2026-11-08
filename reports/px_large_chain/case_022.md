# case_022 · Pod `my-zammad-test-connection`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.containers[0].image<br>P1 serviceAccountName changed: $.spec.serviceAccountName<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 20 | 1 |
| kics | 22 | 4 |
| kubescape | 24 | 8 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 66 | checkov 20, kics 22, kubescape 24 | False |
| 1 | 17 | checkov 3, kics 6, kubescape 8 | True |
| 2 | 13 | checkov 1, kics 4, kubescape 8 | True |
| 3 | 13 | checkov 1, kics 4, kubescape 8 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.automountServiceAccountToken` | security setting |
| `$.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.containers[0].livenessProbe` | security setting |
| `$.spec.containers[0].readinessProbe` | security setting |
| `$.spec.containers[0].resources` | security setting |
| `$.spec.containers[0].securityContext` | security setting |
| `$.spec.securityContext` | security setting |
| `$.spec.serviceAccountName` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,20 +2,61 @@
 kind: Pod
 metadata:
-  name: my-zammad-test-connection
-  labels:
-    helm.sh/chart: zammad-12.4.0
-    app.kubernetes.io/name: zammad
-    app.kubernetes.io/instance: my-zammad
-    app.kubernetes.io/version: 6.3.1-156
-    app.kubernetes.io/managed-by: Helm
   annotations:
     helm.sh/hook: test
+  labels:
+    app.kubernetes.io/instance: my-zammad
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: zammad
+    app.kubernetes.io/version: 6.3.1-156
+    helm.sh/chart: zammad-12.4.0
+  name: my-zammad-test-connection
+  namespace: my-namespace
 spec:
+  automountServiceAccountToken: false
   containers:
-  - name: wget
-    image: busybox
+  - image: busybox@sha256:e9fe3783e2d857b04e7655b8b3e7098d36795d12c8682949b5203255ff3726f8
+    name: wget
+    args:
+    - my-zammad-nginx:8080
     command:
     - wget
-    args:
-    - my-zammad-nginx:8080
+    livenessProbe:
+      httpGet:
+        path: /healthz
+        port: 8080
+      initialDelaySeconds: 3
+      periodSeconds: 3
+    readinessProbe:
+      httpGet:
+        path: /healthz
+        port: 8080
+      initialDelaySeconds: 3
+      periodSeconds: 3
+    resources:
+      limits:
+        cpu: 500m
+        memory: 256Mi
+      requests:
+        cpu: 100m
+        memory: 128Mi
+    securityContext:
+      allowPrivilegeEscalation: false
+      capabilities:
+        drop:
+        - ALL
+      readOnlyRootFilesystem: true
+      runAsNonRoot: true
+      runAsUser: 10000
+      seccompProfile:
+        type: RuntimeDefault
+      sysctls:
+      - name: net.core.somaxconn
+        value: '1024'
   restartPolicy: Never
+  securityContext:
+    allowPrivilegeEscalation: false
+    runAsNonRoot: true
+    runAsUser: 10000
+    seccompProfile:
+      type: RuntimeDefault
+  serviceAccountName: default
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,20 +2,57 @@
 kind: Pod
 metadata:
-  name: my-zammad-test-connection
-  labels:
-    helm.sh/chart: zammad-12.4.0
-    app.kubernetes.io/name: zammad
-    app.kubernetes.io/instance: my-zammad
-    app.kubernetes.io/version: 6.3.1-156
-    app.kubernetes.io/managed-by: Helm
   annotations:
     helm.sh/hook: test
+  labels:
+    app.kubernetes.io/instance: my-zammad
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: zammad
+    app.kubernetes.io/version: 6.3.1-156
+    helm.sh/chart: zammad-12.4.0
+  name: my-zammad-test-connection
+  namespace: my-namespace
 spec:
+  automountServiceAccountToken: false
   containers:
-  - name: wget
-    image: busybox
+  - args:
+    - my-zammad-nginx:8080
     command:
     - wget
-    args:
-    - my-zammad-nginx:8080
+    image: busybox@sha256:e9fe3783e2d857b04e7655b8b3e7098d36795d12c8682949b5203255ff3726f8
+    livenessProbe:
+      httpGet:
+        path: /healthz
+        port: 8080
+      initialDelaySeconds: 3
+      periodSeconds: 3
+    name: wget
+    readinessProbe:
+      httpGet:
+        path: /healthz
+        port: 8080
+      initialDelaySeconds: 3
+      periodSeconds: 3
+    resources:
+      limits:
+        cpu: 500m
+        memory: 256Mi
+      requests:
+        cpu: 100m
+        memory: 128Mi
+    securityContext:
+      runAsNonRoot: true
+      allowPrivilegeEscalation: false
+      readOnlyRootFilesystem: true
+      seccompProfile:
+        type: RuntimeDefault
+      sysctls:
+      - name: net.core.somaxconn
+        value: '1024'
   restartPolicy: Never
+  securityContext:
+    runAsUser: 10000
+    runAsNonRoot: true
+    allowPrivilegeEscalation: false
+    seccompProfile:
+      type: RuntimeDefault
+  serviceAccountName: default
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -41,7 +41,11 @@
         memory: 128Mi
     securityContext:
+      allowPrivilegeEscalation: false
+      capabilities:
+        drop:
+        - ALL
+      readOnlyRootFilesystem: true
       runAsNonRoot: true
-      allowPrivilegeEscalation: false
-      readOnlyRootFilesystem: true
+      runAsUser: 10000
       seccompProfile:
         type: RuntimeDefault
@@ -51,7 +55,7 @@
   restartPolicy: Never
   securityContext:
+    allowPrivilegeEscalation: false
+    runAsNonRoot: true
     runAsUser: 10000
-    runAsNonRoot: true
-    allowPrivilegeEscalation: false
     seccompProfile:
       type: RuntimeDefault
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -15,9 +15,10 @@
   automountServiceAccountToken: false
   containers:
-  - args:
+  - image: busybox@sha256:e9fe3783e2d857b04e7655b8b3e7098d36795d12c8682949b5203255ff3726f8
+    name: wget
+    args:
     - my-zammad-nginx:8080
     command:
     - wget
-    image: busybox@sha256:e9fe3783e2d857b04e7655b8b3e7098d36795d12c8682949b5203255ff3726f8
     livenessProbe:
       httpGet:
@@ -26,5 +27,4 @@
       initialDelaySeconds: 3
       periodSeconds: 3
-    name: wget
     readinessProbe:
       httpGet:
```
</details>

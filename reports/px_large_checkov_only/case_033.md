# case_033 · Pod `my-kubeview-test-connection`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.containers[0].image |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 20 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 20 | checkov 20 | False |
| 1 | 2 | checkov 2 | True |
| 2 | 1 | checkov 1 | True |
| 3 | 1 | checkov 1 | False |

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

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,20 +2,54 @@
 kind: Pod
 metadata:
-  name: my-kubeview-test-connection
-  labels:
-    app.kubernetes.io/name: kubeview
-    helm.sh/chart: kubeview-0.1.31
-    app.kubernetes.io/instance: my-kubeview
-    app.kubernetes.io/version: 0.1.31
-    app.kubernetes.io/managed-by: Helm
   annotations:
     helm.sh/hook: test-success
+  labels:
+    app.kubernetes.io/instance: my-kubeview
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: kubeview
+    app.kubernetes.io/version: 0.1.31
+    helm.sh/chart: kubeview-0.1.31
+  name: my-kubeview-test-connection
+  namespace: my-namespace
 spec:
+  automountServiceAccountToken: false
   containers:
-  - name: wget
-    image: busybox
+  - args:
+    - my-kubeview:80
     command:
     - wget
-    args:
-    - my-kubeview:80
+    image: busybox@sha256:e924ff8c7a0f1e89c6f96b86ef86ee9955b6327f5fb822131c318e97d8265d14
+    livenessProbe:
+      httpGet:
+        path: /
+        port: 80
+      initialDelaySeconds: 5
+      periodSeconds: 10
+    name: wget
+    readinessProbe:
+      httpGet:
+        path: /
+        port: 80
+      initialDelaySeconds: 5
+      periodSeconds: 10
+    resources:
+      limits:
+        cpu: 200m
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
   restartPolicy: Never
+  securityContext:
+    runAsNonRoot: true
+    runAsUser: 10000
+    seccompProfile:
+      type: RuntimeDefault
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,20 +2,54 @@
 kind: Pod
 metadata:
-  name: my-kubeview-test-connection
-  labels:
-    app.kubernetes.io/name: kubeview
-    helm.sh/chart: kubeview-0.1.31
-    app.kubernetes.io/instance: my-kubeview
-    app.kubernetes.io/version: 0.1.31
-    app.kubernetes.io/managed-by: Helm
   annotations:
     helm.sh/hook: test-success
+  labels:
+    app.kubernetes.io/instance: my-kubeview
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: kubeview
+    app.kubernetes.io/version: 0.1.31
+    helm.sh/chart: kubeview-0.1.31
+  name: my-kubeview-test-connection
+  namespace: my-namespace
 spec:
   containers:
-  - name: wget
-    image: busybox
+  - args:
+    - my-kubeview:80
     command:
     - wget
-    args:
-    - my-kubeview:80
+    image: busybox@sha256:e924ff8c7a0f1e89c6f96b86ef86ee9955b6327f5fb822131c318e97d8265d14
+    name: wget
+    securityContext:
+      allowPrivilegeEscalation: false
+      capabilities:
+        drop:
+        - ALL
+      readOnlyRootFilesystem: true
+      runAsNonRoot: true
+      runAsUser: 1000
+    livenessProbe:
+      httpGet:
+        path: /
+        port: 80
+      initialDelaySeconds: 5
+      periodSeconds: 10
+    readinessProbe:
+      httpGet:
+        path: /
+        port: 80
+      initialDelaySeconds: 5
+      periodSeconds: 10
+    resources:
+      requests:
+        cpu: 100m
+        memory: 128Mi
+      limits:
+        cpu: 200m
+        memory: 256Mi
   restartPolicy: Never
+  securityContext:
+    runAsUser: 1000
+    runAsNonRoot: true
+    seccompProfile:
+      type: RuntimeDefault
+  automountServiceAccountToken: false
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -13,4 +13,5 @@
   namespace: my-namespace
 spec:
+  automountServiceAccountToken: false
   containers:
   - args:
@@ -19,5 +20,24 @@
     - wget
     image: busybox@sha256:e924ff8c7a0f1e89c6f96b86ef86ee9955b6327f5fb822131c318e97d8265d14
+    livenessProbe:
+      httpGet:
+        path: /
+        port: 80
+      initialDelaySeconds: 5
+      periodSeconds: 10
     name: wget
+    readinessProbe:
+      httpGet:
+        path: /
+        port: 80
+      initialDelaySeconds: 5
+      periodSeconds: 10
+    resources:
+      limits:
+        cpu: 200m
+        memory: 256Mi
+      requests:
+        cpu: 100m
+        memory: 128Mi
     securityContext:
       allowPrivilegeEscalation: false
@@ -27,29 +47,9 @@
       readOnlyRootFilesystem: true
       runAsNonRoot: true
-      runAsUser: 1000
-    livenessProbe:
-      httpGet:
-        path: /
-        port: 80
-      initialDelaySeconds: 5
-      periodSeconds: 10
-    readinessProbe:
-      httpGet:
-        path: /
-        port: 80
-      initialDelaySeconds: 5
-      periodSeconds: 10
-    resources:
-      requests:
-        cpu: 100m
-        memory: 128Mi
-      limits:
-        cpu: 200m
-        memory: 256Mi
+      runAsUser: 10000
   restartPolicy: Never
   securityContext:
-    runAsUser: 1000
     runAsNonRoot: true
+    runAsUser: 10000
     seccompProfile:
       type: RuntimeDefault
-  automountServiceAccountToken: false
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>

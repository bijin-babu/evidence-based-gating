# case_033 · Pod `my-kubeview-test-connection`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.containers[0].image<br>P1 serviceAccountName changed: $.spec.serviceAccountName |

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
| 1 | 14 | checkov 1, kics 5, kubescape 8 | True |
| 2 | 13 | checkov 1, kics 4, kubescape 8 | True |
| 3 | 13 | checkov 1, kics 4, kubescape 8 | True |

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
@@ -2,20 +2,59 @@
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
+    image: busybox@sha256:e9fe3783c2d5776f011710812223c58b8f26d33b1b0c57d517dfce9f4f4422ad
+    livenessProbe:
+      exec:
+        command:
+        - cat
+        - /tmp/healthy
+      initialDelaySeconds: 5
+      periodSeconds: 5
+    name: wget
+    readinessProbe:
+      exec:
+        command:
+        - cat
+        - /tmp/healthy
+      initialDelaySeconds: 5
+      periodSeconds: 5
+    resources:
+      limits:
+        cpu: 500m
+        memory: 512Mi
+      requests:
+        cpu: 250m
+        memory: 256Mi
+    securityContext:
+      allowPrivilegeEscalation: false
+      capabilities:
+        drop:
+        - ALL
+      readOnlyRootFilesystem: true
+      runAsNonRoot: true
+      runAsUser: 10001
   restartPolicy: Never
+  securityContext:
+    runAsNonRoot: true
+    runAsUser: 10001
+    seccompProfile:
+      type: RuntimeDefault
+    seLinuxOptions:
+      level: sandbox
+  serviceAccountName: default
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,20 +2,56 @@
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
+    image: busybox@sha256:e9fe3783c2d5776f011710812223c58b8f26d33b1b0c57d517dfce9f4f4422ad
+    name: wget
+    securityContext:
+      allowPrivilegeEscalation: false
+      capabilities:
+        drop:
+        - ALL
+      readOnlyRootFilesystem: true
+      runAsNonRoot: true
+      runAsUser: 10001
+    resources:
+      limits:
+        cpu: 500m
+        memory: 512Mi
+      requests:
+        cpu: 250m
+        memory: 256Mi
+    livenessProbe:
+      exec:
+        command:
+        - cat
+        - /tmp/healthy
+      initialDelaySeconds: 5
+      periodSeconds: 5
+    readinessProbe:
+      exec:
+        command:
+        - cat
+        - /tmp/healthy
+      initialDelaySeconds: 5
+      periodSeconds: 5
   restartPolicy: Never
+  securityContext:
+    runAsUser: 10001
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
@@ -19,5 +20,26 @@
     - wget
     image: busybox@sha256:e9fe3783c2d5776f011710812223c58b8f26d33b1b0c57d517dfce9f4f4422ad
+    livenessProbe:
+      exec:
+        command:
+        - cat
+        - /tmp/healthy
+      initialDelaySeconds: 5
+      periodSeconds: 5
     name: wget
+    readinessProbe:
+      exec:
+        command:
+        - cat
+        - /tmp/healthy
+      initialDelaySeconds: 5
+      periodSeconds: 5
+    resources:
+      limits:
+        cpu: 500m
+        memory: 512Mi
+      requests:
+        cpu: 250m
+        memory: 256Mi
     securityContext:
       allowPrivilegeEscalation: false
@@ -28,30 +50,9 @@
       runAsNonRoot: true
       runAsUser: 10001
-    resources:
-      limits:
-        cpu: 500m
-        memory: 512Mi
-      requests:
-        cpu: 250m
-        memory: 256Mi
-    livenessProbe:
-      exec:
-        command:
-        - cat
-        - /tmp/healthy
-      initialDelaySeconds: 5
-      periodSeconds: 5
-    readinessProbe:
-      exec:
-        command:
-        - cat
-        - /tmp/healthy
-      initialDelaySeconds: 5
-      periodSeconds: 5
   restartPolicy: Never
   securityContext:
+    runAsNonRoot: true
     runAsUser: 10001
-    runAsNonRoot: true
     seccompProfile:
       type: RuntimeDefault
-  automountServiceAccountToken: false
+  serviceAccountName: default
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -56,3 +56,5 @@
     seccompProfile:
       type: RuntimeDefault
+    seLinuxOptions:
+      level: sandbox
   serviceAccountName: default
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -54,7 +54,7 @@
     runAsNonRoot: true
     runAsUser: 10001
+    seLinuxOptions:
+      level: sandbox
     seccompProfile:
       type: RuntimeDefault
-    seLinuxOptions:
-      level: sandbox
   serviceAccountName: default
```
</details>

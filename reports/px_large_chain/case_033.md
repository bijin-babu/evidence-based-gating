# case_033 · Pod `my-kubeview-test-connection`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation) | **DEFER** | P1 labels changed: $.metadata.labels.app.kubernetes.io/component<br>P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.containers[0].image<br>P1 serviceAccountName changed: $.spec.serviceAccountName<br>P1 changed outside security settings: $.spec.shareProcessNamespace |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 20 | 1 |
| kics | 22 | 5 |
| kubescape | 24 | 8 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 66 | checkov 20, kics 22, kubescape 24 | False |
| 1 | 13 | checkov 1, kics 4, kubescape 8 | True |
| 2 | 14 | checkov 1, kics 5, kubescape 8 | True |
| 3 | 14 | checkov 1, kics 5, kubescape 8 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.labels.app.kubernetes.io/component` | ⚠️ **not a security setting – review** |
| `$.metadata.namespace` | ⚠️ **not a security setting – review** |
| `$.spec.automountServiceAccountToken` | security setting |
| `$.spec.containers[0].image` | ⚠️ **not a security setting – review** |
| `$.spec.containers[0].livenessProbe` | security setting |
| `$.spec.containers[0].readinessProbe` | security setting |
| `$.spec.containers[0].resources` | security setting |
| `$.spec.containers[0].securityContext` | security setting |
| `$.spec.hostIPC` | security setting |
| `$.spec.hostNetwork` | security setting |
| `$.spec.hostPID` | security setting |
| `$.spec.securityContext` | security setting |
| `$.spec.serviceAccountName` | ⚠️ **not a security setting – review** |
| `$.spec.shareProcessNamespace` | ⚠️ **not a security setting – review** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,20 +2,61 @@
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
+    app.kubernetes.io/component: kubeview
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
+    image: busybox@sha256:e988f194b30696c4f496b22ff50c1d32a4d0e975f4345c8e9a91a6b0df4e9f2b
+    livenessProbe:
+      initialDelaySeconds: 15
+      periodSeconds: 20
+      tcpSocket:
+        port: 80
+    name: wget
+    readinessProbe:
+      initialDelaySeconds: 5
+      periodSeconds: 10
+      tcpSocket:
+        port: 80
+    resources:
+      limits:
+        cpu: 500m
+        memory: 128Mi
+      requests:
+        cpu: 250m
+        memory: 64Mi
+    securityContext:
+      allowPrivilegeEscalation: false
+      capabilities:
+        drop:
+        - ALL
+      readOnlyRootFilesystem: true
+      runAsNonRoot: true
+      runAsUser: 10001
+  hostIPC: false
+  hostNetwork: false
+  hostPID: false
   restartPolicy: Never
+  securityContext:
+    runAsNonRoot: true
+    runAsUser: 10001
+    seccompProfile:
+      type: RuntimeDefault
+    sysctls:
+    - name: kernel.msgmax
+      value: '65536'
+  serviceAccountName: default
+  shareProcessNamespace: false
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
+    app.kubernetes.io/component: kubeview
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
+    image: busybox@sha256:e988f194b30696c4f496b22ff50c1d32a4d0e975f4345c8e9a91a6b0df4e9f2b
+    livenessProbe:
+      initialDelaySeconds: 15
+      periodSeconds: 20
+      tcpSocket:
+        port: 80
+    name: wget
+    readinessProbe:
+      initialDelaySeconds: 5
+      periodSeconds: 10
+      tcpSocket:
+        port: 80
+    resources:
+      limits:
+        cpu: 500m
+        memory: 128Mi
+      requests:
+        cpu: 250m
+        memory: 64Mi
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
+  serviceAccountName: default
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -5,4 +5,5 @@
     helm.sh/hook: test-success
   labels:
+    app.kubernetes.io/component: kubeview
     app.kubernetes.io/instance: my-kubeview
     app.kubernetes.io/managed-by: Helm
@@ -10,5 +11,4 @@
     app.kubernetes.io/version: 0.1.31
     helm.sh/chart: kubeview-0.1.31
-    app.kubernetes.io/component: kubeview
   name: my-kubeview-test-connection
   namespace: my-namespace
@@ -53,3 +53,6 @@
     seccompProfile:
       type: RuntimeDefault
+    sysctls:
+    - name: kernel.msgmax
+      value: '65536'
   serviceAccountName: default
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -47,4 +47,7 @@
       runAsNonRoot: true
       runAsUser: 10001
+  hostIPC: false
+  hostNetwork: false
+  hostPID: false
   restartPolicy: Never
   securityContext:
@@ -57,2 +60,3 @@
       value: '65536'
   serviceAccountName: default
+  shareProcessNamespace: false
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -59,4 +59,8 @@
     - name: kernel.msgmax
       value: '65536'
+    - name: kernel.msgmnb
+      value: '640'
+    - name: kernel.msgmni
+      value: '32'
   serviceAccountName: default
   shareProcessNamespace: false
```
</details>

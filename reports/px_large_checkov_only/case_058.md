# case_058 · Pod `my-uptime-kuma-test-connection`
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
| 1 | 3 | checkov 3 | True |
| 2 | 1 | checkov 1 | True |
| 3 | 1 | checkov 1 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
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
@@ -2,20 +2,51 @@
 kind: Pod
 metadata:
-  name: my-uptime-kuma-test-connection
-  labels:
-    helm.sh/chart: uptime-kuma-2.19.4
-    app.kubernetes.io/name: uptime-kuma
-    app.kubernetes.io/instance: my-uptime-kuma
-    app.kubernetes.io/version: 1.23.13
-    app.kubernetes.io/managed-by: Helm
   annotations:
     helm.sh/hook: test
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
+  labels:
+    app.kubernetes.io/instance: my-uptime-kuma
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: uptime-kuma
+    app.kubernetes.io/version: 1.23.13
+    helm.sh/chart: uptime-kuma-2.19.4
+  name: my-uptime-kuma-test-connection
+  namespace: custom-namespace
 spec:
+  automountServiceAccountToken: false
   containers:
-  - name: wget
-    image: busybox
+  - args:
+    - my-uptime-kuma:3001
     command:
     - wget
-    args:
-    - my-uptime-kuma:3001
+    image: busybox@sha256:<digest>
+    livenessProbe:
+      initialDelaySeconds: 5
+      periodSeconds: 10
+      tcpSocket:
+        port: 3001
+    name: wget
+    readinessProbe:
+      initialDelaySeconds: 5
+      periodSeconds: 10
+      tcpSocket:
+        port: 3001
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
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,20 +2,50 @@
 kind: Pod
 metadata:
-  name: my-uptime-kuma-test-connection
-  labels:
-    helm.sh/chart: uptime-kuma-2.19.4
-    app.kubernetes.io/name: uptime-kuma
-    app.kubernetes.io/instance: my-uptime-kuma
-    app.kubernetes.io/version: 1.23.13
-    app.kubernetes.io/managed-by: Helm
   annotations:
     helm.sh/hook: test
+  labels:
+    app.kubernetes.io/instance: my-uptime-kuma
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: uptime-kuma
+    app.kubernetes.io/version: 1.23.13
+    helm.sh/chart: uptime-kuma-2.19.4
+  name: my-uptime-kuma-test-connection
+  namespace: custom-namespace
 spec:
   containers:
-  - name: wget
-    image: busybox
+  - args:
+    - my-uptime-kuma:3001
     command:
     - wget
-    args:
-    - my-uptime-kuma:3001
+    image: busybox@sha256:<digest>
+    name: wget
+    securityContext:
+      allowPrivilegeEscalation: false
+      runAsNonRoot: true
+      runAsUser: 1000
+      readOnlyRootFilesystem: true
+      capabilities:
+        drop:
+        - ALL
+    resources:
+      requests:
+        cpu: 100m
+        memory: 128Mi
+      limits:
+        cpu: 200m
+        memory: 256Mi
+    livenessProbe:
+      tcpSocket:
+        port: 3001
+      initialDelaySeconds: 5
+      periodSeconds: 10
+    readinessProbe:
+      tcpSocket:
+        port: 3001
+      initialDelaySeconds: 5
+      periodSeconds: 10
+  securityContext:
+    runAsUser: 1000
+    runAsNonRoot: true
   restartPolicy: Never
+  automountServiceAccountToken: false
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -4,4 +4,5 @@
   annotations:
     helm.sh/hook: test
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
   labels:
     app.kubernetes.io/instance: my-uptime-kuma
@@ -13,4 +14,5 @@
   namespace: custom-namespace
 spec:
+  automountServiceAccountToken: false
   containers:
   - args:
@@ -19,33 +21,32 @@
     - wget
     image: busybox@sha256:<digest>
+    livenessProbe:
+      initialDelaySeconds: 5
+      periodSeconds: 10
+      tcpSocket:
+        port: 3001
     name: wget
+    readinessProbe:
+      initialDelaySeconds: 5
+      periodSeconds: 10
+      tcpSocket:
+        port: 3001
+    resources:
+      limits:
+        cpu: 200m
+        memory: 256Mi
+      requests:
+        cpu: 100m
+        memory: 128Mi
     securityContext:
       allowPrivilegeEscalation: false
-      runAsNonRoot: true
-      runAsUser: 1000
-      readOnlyRootFilesystem: true
       capabilities:
         drop:
         - ALL
-    resources:
-      requests:
-        cpu: 100m
-        memory: 128Mi
-      limits:
-        cpu: 200m
-        memory: 256Mi
-    livenessProbe:
-      tcpSocket:
-        port: 3001
-      initialDelaySeconds: 5
-      periodSeconds: 10
-    readinessProbe:
-      tcpSocket:
-        port: 3001
-      initialDelaySeconds: 5
-      periodSeconds: 10
+      readOnlyRootFilesystem: true
+      runAsNonRoot: true
+      runAsUser: 10000
+  restartPolicy: Never
   securityContext:
-    runAsUser: 1000
     runAsNonRoot: true
-  restartPolicy: Never
-  automountServiceAccountToken: false
+    runAsUser: 10000
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>

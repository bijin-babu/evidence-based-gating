# case_041 · Pod `my-nacos-test`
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
| kubescape | 25 | 7 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 67 | checkov 20, kics 22, kubescape 25 | False |
| 1 | 22 | checkov 3, kics 8, kubescape 11 | True |
| 2 | 13 | checkov 1, kics 4, kubescape 8 | True |
| 3 | 12 | checkov 1, kics 4, kubescape 7 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.metadata.labels` | review: allowed at standard level (namespace / image tag / labels) |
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
@@ -2,13 +2,20 @@
 kind: Pod
 metadata:
-  name: my-nacos-test
   annotations:
     helm.sh/hook: test-success
     helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
+  labels:
+    app: my-nacos-test
+    app.kubernetes.io/name: my-nacos-test
+    app.kubernetes.io/instance: my-nacos-test
+    app.kubernetes.io/version: 1.0.0
+    app.kubernetes.io/managed-by: helm
+  name: my-nacos-test
+  namespace: custom-namespace
 spec:
+  automountServiceAccountToken: false
   containers:
-  - name: my-nacos-test
-    image: nginx:latest
-    command:
+  - command:
     - sh
     - -c
@@ -19,3 +26,38 @@
     - name: NACOS_SERVICE_HOST
       value: my-nacos
+    image: nginx@sha256:e9afc61c3ef9697836c3f6b31b4539873b303db1082f0b8979b97f9bb8c270d6
+    livenessProbe:
+      httpGet:
+        path: /healthz
+        port: 8080
+      initialDelaySeconds: 3
+      periodSeconds: 3
+    name: my-nacos-test
+    readinessProbe:
+      httpGet:
+        path: /healthz
+        port: 8080
+      initialDelaySeconds: 3
+      periodSeconds: 3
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
+      runAsUser: 10000
   restartPolicy: Never
+  securityContext:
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
@@ -2,13 +2,13 @@
 kind: Pod
 metadata:
-  name: my-nacos-test
   annotations:
     helm.sh/hook: test-success
     helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
+  name: my-nacos-test
+  namespace: custom-namespace
 spec:
   containers:
-  - name: my-nacos-test
-    image: nginx:latest
-    command:
+  - command:
     - sh
     - -c
@@ -19,3 +19,33 @@
     - name: NACOS_SERVICE_HOST
       value: my-nacos
+    image: nginx@sha256:e9afc61c3ef9697836c3f6b31b4539873b303db1082f0b8979b97f9bb8c270d6
+    name: my-nacos-test
+    securityContext:
+      allowPrivilegeEscalation: false
+      capabilities:
+        drop:
+        - ALL
+      readOnlyRootFilesystem: true
+      runAsNonRoot: true
+      runAsUser: 1000
+    resources:
+      limits:
+        cpu: 500m
+        memory: 512Mi
+      requests:
+        cpu: 250m
+        memory: 256Mi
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
   restartPolicy: Never
+  automountServiceAccountToken: false
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -8,5 +8,13 @@
   name: my-nacos-test
   namespace: custom-namespace
+  labels:
+    app: my-nacos-test
 spec:
+  automountServiceAccountToken: false
+  securityContext:
+    runAsUser: 10000
+    runAsNonRoot: true
+    seccompProfile:
+      type: RuntimeDefault
   containers:
   - command:
@@ -20,5 +28,24 @@
       value: my-nacos
     image: nginx@sha256:e9afc61c3ef9697836c3f6b31b4539873b303db1082f0b8979b97f9bb8c270d6
+    livenessProbe:
+      httpGet:
+        path: /healthz
+        port: 8080
+      initialDelaySeconds: 3
+      periodSeconds: 3
     name: my-nacos-test
+    readinessProbe:
+      httpGet:
+        path: /healthz
+        port: 8080
+      initialDelaySeconds: 3
+      periodSeconds: 3
+    resources:
+      limits:
+        cpu: 500m
+        memory: 512Mi
+      requests:
+        cpu: 250m
+        memory: 256Mi
     securityContext:
       allowPrivilegeEscalation: false
@@ -28,24 +55,5 @@
       readOnlyRootFilesystem: true
       runAsNonRoot: true
-      runAsUser: 1000
-    resources:
-      limits:
-        cpu: 500m
-        memory: 512Mi
-      requests:
-        cpu: 250m
-        memory: 256Mi
-    livenessProbe:
-      httpGet:
-        path: /healthz
-        port: 8080
-      initialDelaySeconds: 3
-      periodSeconds: 3
-    readinessProbe:
-      httpGet:
-        path: /healthz
-        port: 8080
-      initialDelaySeconds: 3
-      periodSeconds: 3
+      runAsUser: 10000
   restartPolicy: Never
-  automountServiceAccountToken: false
+  serviceAccountName: default
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -6,15 +6,14 @@
     helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded
     seccomp.security.alpha.kubernetes.io/pod: runtime/default
+  labels:
+    app: my-nacos-test
+    app.kubernetes.io/name: my-nacos-test
+    app.kubernetes.io/instance: my-nacos-test
+    app.kubernetes.io/version: 1.0.0
+    app.kubernetes.io/managed-by: helm
   name: my-nacos-test
   namespace: custom-namespace
-  labels:
-    app: my-nacos-test
 spec:
   automountServiceAccountToken: false
-  securityContext:
-    runAsUser: 10000
-    runAsNonRoot: true
-    seccompProfile:
-      type: RuntimeDefault
   containers:
   - command:
@@ -57,3 +56,8 @@
       runAsUser: 10000
   restartPolicy: Never
+  securityContext:
+    runAsNonRoot: true
+    runAsUser: 10000
+    seccompProfile:
+      type: RuntimeDefault
   serviceAccountName: default
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -8,8 +8,8 @@
   labels:
     app: my-nacos-test
+    app.kubernetes.io/instance: my-nacos-test
+    app.kubernetes.io/managed-by: helm
     app.kubernetes.io/name: my-nacos-test
-    app.kubernetes.io/instance: my-nacos-test
     app.kubernetes.io/version: 1.0.0
-    app.kubernetes.io/managed-by: helm
   name: my-nacos-test
   namespace: custom-namespace
```
</details>

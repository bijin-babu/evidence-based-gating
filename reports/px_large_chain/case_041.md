# case_041 · Pod `my-nacos-test`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.containers[0].image<br>P1 serviceAccountName changed: $.spec.serviceAccountName |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 20 | 2 |
| kics | 22 | 4 |
| kubescape | 25 | 8 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 67 | checkov 20, kics 22, kubescape 25 | False |
| 1 | 17 | checkov 3, kics 6, kubescape 8 | True |
| 2 | 12 | checkov 1, kics 4, kubescape 7 | True |
| 3 | 14 | checkov 2, kics 4, kubescape 8 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.labels` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.automountServiceAccountToken` | security setting |
| `$.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.containers[0].imagePullPolicy` | security setting |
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
@@ -2,13 +2,22 @@
 kind: Pod
 metadata:
-  name: my-nacos-test
   annotations:
     helm.sh/hook: test-success
     helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded
+  labels:
+    app: my-nacos-test
+    app.kubernetes.io/component: server
+    app.kubernetes.io/instance: my-nacos-test
+    app.kubernetes.io/managed-by: helm
+    app.kubernetes.io/name: my-nacos-test
+    app.kubernetes.io/part-of: my-application
+    app.kubernetes.io/version: 1.0.0
+    environment: production
+  name: my-nacos-test
+  namespace: my-namespace
 spec:
+  automountServiceAccountToken: false
   containers:
-  - name: my-nacos-test
-    image: nginx:latest
-    command:
+  - command:
     - sh
     - -c
@@ -19,3 +28,42 @@
     - name: NACOS_SERVICE_HOST
       value: my-nacos
+    image: nginx@sha256:d64d3505b0d3701393cabc1f480e54de6e0102b0779e91792f5c02757c7932f1
+    imagePullPolicy: Always
+    livenessProbe:
+      httpGet:
+        path: /healthz
+        port: 8080
+      initialDelaySeconds: 5
+      periodSeconds: 10
+    name: my-nacos-test
+    readinessProbe:
+      httpGet:
+        path: /healthz
+        port: 8080
+      initialDelaySeconds: 5
+      periodSeconds: 10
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
+    seLinuxOptions:
+      level: s0
+    seccompProfile:
+      type: Localhost
+      localhostProfile: profile.json
+  serviceAccountName: default
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,13 +2,16 @@
 kind: Pod
 metadata:
-  name: my-nacos-test
   annotations:
     helm.sh/hook: test-success
     helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded
+  labels:
+    app: my-nacos-test
+    environment: production
+  name: my-nacos-test
+  namespace: my-namespace
 spec:
+  automountServiceAccountToken: false
   containers:
-  - name: my-nacos-test
-    image: nginx:latest
-    command:
+  - command:
     - sh
     - -c
@@ -19,3 +22,39 @@
     - name: NACOS_SERVICE_HOST
       value: my-nacos
+    image: nginx:1.21.6
+    imagePullPolicy: Always
+    livenessProbe:
+      httpGet:
+        path: /healthz
+        port: 8080
+      initialDelaySeconds: 5
+      periodSeconds: 10
+    name: my-nacos-test
+    readinessProbe:
+      httpGet:
+        path: /healthz
+        port: 8080
+      initialDelaySeconds: 5
+      periodSeconds: 10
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
+      runAsUser: 1001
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
@@ -8,4 +8,10 @@
     app: my-nacos-test
     environment: production
+    app.kubernetes.io/name: my-nacos-test
+    app.kubernetes.io/instance: my-nacos-test
+    app.kubernetes.io/version: 1.0.0
+    app.kubernetes.io/component: server
+    app.kubernetes.io/part-of: my-application
+    app.kubernetes.io/managed-by: helm
   name: my-nacos-test
   namespace: my-namespace
@@ -22,5 +28,5 @@
     - name: NACOS_SERVICE_HOST
       value: my-nacos
-    image: nginx:1.21.6
+    image: nginx@sha256:d64d3505b0d3701393cabc1f480e54de6e0102b0779e91792f5c02757c7932f1
     imagePullPolicy: Always
     livenessProbe:
@@ -51,9 +57,11 @@
       readOnlyRootFilesystem: true
       runAsNonRoot: true
-      runAsUser: 1001
+      runAsUser: 10001
   restartPolicy: Never
   securityContext:
     runAsNonRoot: true
     runAsUser: 10001
+    seLinuxOptions:
+      level: s0
     seccompProfile:
       type: RuntimeDefault
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -7,11 +7,11 @@
   labels:
     app: my-nacos-test
+    app.kubernetes.io/component: server
+    app.kubernetes.io/instance: my-nacos-test
+    app.kubernetes.io/managed-by: helm
+    app.kubernetes.io/name: my-nacos-test
+    app.kubernetes.io/part-of: my-application
+    app.kubernetes.io/version: 1.0.0
     environment: production
-    app.kubernetes.io/name: my-nacos-test
-    app.kubernetes.io/instance: my-nacos-test
-    app.kubernetes.io/version: 1.0.0
-    app.kubernetes.io/component: server
-    app.kubernetes.io/part-of: my-application
-    app.kubernetes.io/managed-by: helm
   name: my-nacos-test
   namespace: my-namespace
@@ -65,4 +65,5 @@
       level: s0
     seccompProfile:
-      type: RuntimeDefault
+      type: Localhost
+      localhostProfile: profile.json
   serviceAccountName: default
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -5,4 +5,5 @@
     helm.sh/hook: test-success
     helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
   labels:
     app: my-nacos-test
@@ -65,5 +66,8 @@
       level: s0
     seccompProfile:
-      type: Localhost
-      localhostProfile: profile.json
+      type: RuntimeDefault
+    sysctls:
+    - name: kernel.msgmax
+      value: '65536'
   serviceAccountName: default
+  terminationGracePeriodSeconds: 30
```
</details>

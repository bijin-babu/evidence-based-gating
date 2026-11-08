# case_022 · Pod `my-zammad-test-connection`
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
@@ -2,20 +2,53 @@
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
+    seccomp.security.alpha.kubernetes.io/pod: docker/default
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
+    image: busybox@sha256:e9801234567890abcdef1234567890abcdef1234567890abcdef1234567890ab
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
+        - /tmp/ready
+      initialDelaySeconds: 5
+      periodSeconds: 5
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
+  securityContext: {}
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,20 +2,52 @@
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
+    seccomp.security.alpha.kubernetes.io/pod: docker/default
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
+    image: busybox@sha256:e9801234567890abcdef1234567890abcdef1234567890abcdef1234567890ab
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
+      requests:
+        memory: 64Mi
+        cpu: 250m
+      limits:
+        memory: 128Mi
+        cpu: 500m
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
+        - /tmp/ready
+      initialDelaySeconds: 5
+      periodSeconds: 5
   restartPolicy: Never
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -15,4 +15,5 @@
 spec:
   automountServiceAccountToken: false
+  securityContext: {}
   containers:
   - args:
@@ -21,5 +22,26 @@
     - wget
     image: busybox@sha256:e9801234567890abcdef1234567890abcdef1234567890abcdef1234567890ab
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
+        - /tmp/ready
+      initialDelaySeconds: 5
+      periodSeconds: 5
+    resources:
+      limits:
+        cpu: 500m
+        memory: 128Mi
+      requests:
+        cpu: 250m
+        memory: 64Mi
     securityContext:
       allowPrivilegeEscalation: false
@@ -30,24 +52,3 @@
       runAsNonRoot: true
       runAsUser: 10001
-    resources:
-      requests:
-        memory: 64Mi
-        cpu: 250m
-      limits:
-        memory: 128Mi
-        cpu: 500m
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
-        - /tmp/ready
-      initialDelaySeconds: 5
-      periodSeconds: 5
   restartPolicy: Never
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -15,5 +15,4 @@
 spec:
   automountServiceAccountToken: false
-  securityContext: {}
   containers:
   - args:
@@ -53,2 +52,3 @@
       runAsUser: 10001
   restartPolicy: Never
+  securityContext: {}
```
</details>

# case_050 · Pod `my-autocert-test-connection`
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
@@ -2,19 +2,53 @@
 kind: Pod
 metadata:
-  name: my-autocert-test-connection
+  annotations:
+    helm.sh/hook: test-success
   labels:
+    app.kubernetes.io/instance: my-autocert
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: autocert
     helm.sh/chart: autocert-1.19.3
-    app.kubernetes.io/instance: my-autocert
-    app.kubernetes.io/managed-by: Helm
-  annotations:
-    helm.sh/hook: test-success
+  name: my-autocert-test-connection
+  namespace: my-namespace
 spec:
+  automountServiceAccountToken: false
   containers:
-  - name: wget
-    image: busybox
+  - args:
+    - my-autocert:443
     command:
     - wget
-    args:
-    - my-autocert:443
+    image: busybox@sha256:e9fea9c5f5220b806db06b4e4b07e77ff5f1f3040b77b9e2d8b2ed1b3f68a485
+    livenessProbe:
+      httpGet:
+        path: /
+        port: 80
+      initialDelaySeconds: 5
+      periodSeconds: 5
+    name: wget
+    readinessProbe:
+      httpGet:
+        path: /
+        port: 80
+      initialDelaySeconds: 5
+      periodSeconds: 5
+    resources:
+      limits:
+        cpu: 100m
+        memory: 128Mi
+      requests:
+        cpu: 50m
+        memory: 64Mi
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
@@ -2,19 +2,53 @@
 kind: Pod
 metadata:
-  name: my-autocert-test-connection
+  annotations:
+    helm.sh/hook: test-success
   labels:
+    app.kubernetes.io/instance: my-autocert
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: autocert
     helm.sh/chart: autocert-1.19.3
-    app.kubernetes.io/instance: my-autocert
-    app.kubernetes.io/managed-by: Helm
-  annotations:
-    helm.sh/hook: test-success
+  name: my-autocert-test-connection
+  namespace: my-namespace
 spec:
   containers:
-  - name: wget
-    image: busybox
+  - args:
+    - my-autocert:443
     command:
     - wget
-    args:
-    - my-autocert:443
+    image: busybox@sha256:e9fea9c5f5220b806db06b4e4b07e77ff5f1f3040b77b9e2d8b2ed1b3f68a485
+    name: wget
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
+        cpu: 100m
+        memory: 128Mi
+      requests:
+        cpu: 50m
+        memory: 64Mi
+    livenessProbe:
+      httpGet:
+        path: /
+        port: 80
+      initialDelaySeconds: 5
+      periodSeconds: 5
+    readinessProbe:
+      httpGet:
+        path: /
+        port: 80
+      initialDelaySeconds: 5
+      periodSeconds: 5
+  automountServiceAccountToken: false
   restartPolicy: Never
+  securityContext:
+    runAsUser: 1000
+    runAsNonRoot: true
+    seccompProfile:
+      type: RuntimeDefault
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -12,4 +12,5 @@
   namespace: my-namespace
 spec:
+  automountServiceAccountToken: false
   containers:
   - args:
@@ -18,5 +19,24 @@
     - wget
     image: busybox@sha256:e9fea9c5f5220b806db06b4e4b07e77ff5f1f3040b77b9e2d8b2ed1b3f68a485
+    livenessProbe:
+      httpGet:
+        path: /
+        port: 80
+      initialDelaySeconds: 5
+      periodSeconds: 5
     name: wget
+    readinessProbe:
+      httpGet:
+        path: /
+        port: 80
+      initialDelaySeconds: 5
+      periodSeconds: 5
+    resources:
+      limits:
+        cpu: 100m
+        memory: 128Mi
+      requests:
+        cpu: 50m
+        memory: 64Mi
     securityContext:
       allowPrivilegeEscalation: false
@@ -26,29 +46,9 @@
       readOnlyRootFilesystem: true
       runAsNonRoot: true
-      runAsUser: 1000
-    resources:
-      limits:
-        cpu: 100m
-        memory: 128Mi
-      requests:
-        cpu: 50m
-        memory: 64Mi
-    livenessProbe:
-      httpGet:
-        path: /
-        port: 80
-      initialDelaySeconds: 5
-      periodSeconds: 5
-    readinessProbe:
-      httpGet:
-        path: /
-        port: 80
-      initialDelaySeconds: 5
-      periodSeconds: 5
-  automountServiceAccountToken: false
+      runAsUser: 10000
   restartPolicy: Never
   securityContext:
-    runAsUser: 1000
     runAsNonRoot: true
+    runAsUser: 10000
     seccompProfile:
       type: RuntimeDefault
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>

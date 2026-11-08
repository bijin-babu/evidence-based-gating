# case_050 · Pod `my-autocert-test-connection`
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
| 1 | 16 | checkov 2, kics 6, kubescape 8 | True |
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
@@ -2,19 +2,56 @@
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
+    image: busybox:1.35.0@sha256:e9996919e7492503e115ce98b20b1c8f5aa80431f9e31849a20b9a2f3272e189
+    livenessProbe:
+      httpGet:
+        path: /healthz
+        port: 8080
+      initialDelaySeconds: 3
+      periodSeconds: 3
+    name: wget
+    readinessProbe:
+      httpGet:
+        path: /ready
+        port: 8080
+      initialDelaySeconds: 3
+      periodSeconds: 3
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
+    seLinuxOptions:
+      level: sandbox
+  serviceAccountName: default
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
+    image: busybox:1.35.0@sha256:e9996919e7492503e115ce98b20b1c8f5aa80431f9e31849a20b9a2f3272e189
+    name: wget
+    securityContext:
+      runAsNonRoot: true
+      runAsUser: 1001
+      readOnlyRootFilesystem: true
+      allowPrivilegeEscalation: false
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
+      httpGet:
+        path: /healthz
+        port: 8080
+      initialDelaySeconds: 3
+      periodSeconds: 3
+    readinessProbe:
+      httpGet:
+        path: /ready
+        port: 8080
+      initialDelaySeconds: 3
+      periodSeconds: 3
+  securityContext:
+    runAsNonRoot: true
+    runAsUser: 1001
+    seccompProfile:
+      type: RuntimeDefault
+  automountServiceAccountToken: false
   restartPolicy: Never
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
@@ -18,20 +19,4 @@
     - wget
     image: busybox:1.35.0@sha256:e9996919e7492503e115ce98b20b1c8f5aa80431f9e31849a20b9a2f3272e189
-    name: wget
-    securityContext:
-      runAsNonRoot: true
-      runAsUser: 1001
-      readOnlyRootFilesystem: true
-      allowPrivilegeEscalation: false
-      capabilities:
-        drop:
-        - ALL
-    resources:
-      requests:
-        cpu: 100m
-        memory: 128Mi
-      limits:
-        cpu: 200m
-        memory: 256Mi
     livenessProbe:
       httpGet:
@@ -40,4 +25,5 @@
       initialDelaySeconds: 3
       periodSeconds: 3
+    name: wget
     readinessProbe:
       httpGet:
@@ -46,9 +32,24 @@
       initialDelaySeconds: 3
       periodSeconds: 3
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
+  restartPolicy: Never
   securityContext:
     runAsNonRoot: true
-    runAsUser: 1001
+    runAsUser: 10000
     seccompProfile:
       type: RuntimeDefault
-  automountServiceAccountToken: false
-  restartPolicy: Never
+  serviceAccountName: default
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -53,3 +53,5 @@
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
@@ -51,7 +51,7 @@
     runAsNonRoot: true
     runAsUser: 10000
+    seLinuxOptions:
+      level: sandbox
     seccompProfile:
       type: RuntimeDefault
-    seLinuxOptions:
-      level: sandbox
   serviceAccountName: default
```
</details>

# case_041 · Pod `my-nacos-test`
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
@@ -2,13 +2,13 @@
 kind: Pod
 metadata:
-  name: my-nacos-test
   annotations:
     helm.sh/hook: test-success
     helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded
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
@@ -19,3 +19,37 @@
     - name: NACOS_SERVICE_HOST
       value: my-nacos
+    image: nginx@sha256:e9afc49b319767195f3d12f70cd63428ef68bb99662ff95acebbeb99cf6850cc
+    livenessProbe:
+      httpGet:
+        path: /
+        port: 80
+      initialDelaySeconds: 10
+      periodSeconds: 5
+    name: my-nacos-test
+    readinessProbe:
+      httpGet:
+        path: /
+        port: 80
+      initialDelaySeconds: 10
+      periodSeconds: 5
+    resources:
+      limits:
+        cpu: '1'
+        memory: 512Mi
+      requests:
+        cpu: 500m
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
@@ -19,3 +19,37 @@
     - name: NACOS_SERVICE_HOST
       value: my-nacos
+    image: nginx@sha256:e9afc49b319767195f3d12f70cd63428ef68bb99662ff95acebbeb99cf6850cc
+    name: my-nacos-test
+    livenessProbe:
+      httpGet:
+        path: /
+        port: 80
+      initialDelaySeconds: 10
+      periodSeconds: 5
+    readinessProbe:
+      httpGet:
+        path: /
+        port: 80
+      initialDelaySeconds: 10
+      periodSeconds: 5
+    securityContext:
+      runAsNonRoot: true
+      runAsUser: 1000
+      readOnlyRootFilesystem: true
+      allowPrivilegeEscalation: false
+      capabilities:
+        drop:
+        - ALL
+    resources:
+      requests:
+        cpu: 500m
+        memory: 256Mi
+      limits:
+        cpu: '1'
+        memory: 512Mi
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
@@ -20,5 +20,4 @@
       value: my-nacos
     image: nginx@sha256:e9afc49b319767195f3d12f70cd63428ef68bb99662ff95acebbeb99cf6850cc
-    name: my-nacos-test
     livenessProbe:
       httpGet:
@@ -27,4 +26,5 @@
       initialDelaySeconds: 10
       periodSeconds: 5
+    name: my-nacos-test
     readinessProbe:
       httpGet:
@@ -33,23 +33,23 @@
       initialDelaySeconds: 10
       periodSeconds: 5
+    resources:
+      limits:
+        cpu: '1'
+        memory: 512Mi
+      requests:
+        cpu: 500m
+        memory: 256Mi
     securityContext:
-      runAsNonRoot: true
-      runAsUser: 1000
-      readOnlyRootFilesystem: true
       allowPrivilegeEscalation: false
       capabilities:
         drop:
         - ALL
-    resources:
-      requests:
-        cpu: 500m
-        memory: 256Mi
-      limits:
-        cpu: '1'
-        memory: 512Mi
+      readOnlyRootFilesystem: true
+      runAsNonRoot: true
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

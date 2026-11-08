# case_114 · Pod `grafana-agent-test-probe`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.containers[0].image, $.spec.initContainers[0].image<br>P1 serviceAccountName changed: $.spec.serviceAccountName |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 20 | 1 |
| kics | 22 | 4 |
| kubescape | 25 | 8 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 67 | checkov 20, kics 22, kubescape 25 | False |
| 1 | 25 | checkov 6, kics 10, kubescape 9 | True |
| 2 | 14 | checkov 1, kics 5, kubescape 8 | True |
| 3 | 13 | checkov 1, kics 4, kubescape 8 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.labels` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.automountServiceAccountToken` | security setting |
| `$.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.containers[0].livenessProbe` | security setting |
| `$.spec.containers[0].readinessProbe` | security setting |
| `$.spec.containers[0].resources` | security setting |
| `$.spec.containers[0].securityContext` | security setting |
| `$.spec.initContainers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.initContainers[0].resources` | security setting |
| `$.spec.initContainers[0].securityContext` | security setting |
| `$.spec.securityContext` | security setting |
| `$.spec.serviceAccountName` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,22 +2,75 @@
 kind: Pod
 metadata:
-  name: grafana-agent-test-probe
   annotations:
     helm.sh/hook: test
+    helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded,hook-failed
     helm.sh/hook-weight: '1'
-    helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded,hook-failed
+  labels:
+    app: grafana-agent
+    env: test
+  name: grafana-agent-test-probe
+  namespace: custom-namespace
 spec:
+  automountServiceAccountToken: false
   containers:
-  - name: busybox
-    image: docker.io/library/busybox:latest
+  - args:
+    - grafana-agent-test-operated:8080/-/healthy
     command:
     - wget
-    args:
-    - grafana-agent-test-operated:8080/-/healthy
+    image: docker.io/library/busybox@sha256:e9954f99b7ee7d1e1cf02134f65af7af00e97e500e89c33268419650155a9105
+    livenessProbe:
+      httpGet:
+        path: /-/healthy
+        port: 8080
+      initialDelaySeconds: 15
+      periodSeconds: 20
+    name: busybox
+    readinessProbe:
+      httpGet:
+        path: /-/healthy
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
+      runAsUser: 10000
   initContainers:
-  - name: sleep
-    image: docker.io/library/busybox:latest
-    command:
+  - command:
     - sleep
     - '60'
+    image: docker.io/library/busybox@sha256:e9954f99b7ee7d1e1cf02134f65af7af00e97e500e89c33268419650155a9105
+    name: sleep
+    resources:
+      limits:
+        cpu: 100m
+        memory: 64Mi
+      requests:
+        cpu: 50m
+        memory: 32Mi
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
@@ -2,22 +2,64 @@
 kind: Pod
 metadata:
-  name: grafana-agent-test-probe
   annotations:
     helm.sh/hook: test
+    helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded,hook-failed
     helm.sh/hook-weight: '1'
-    helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded,hook-failed
+  name: grafana-agent-test-probe
+  namespace: custom-namespace
 spec:
   containers:
-  - name: busybox
-    image: docker.io/library/busybox:latest
+  - args:
+    - grafana-agent-test-operated:8080/-/healthy
     command:
     - wget
-    args:
-    - grafana-agent-test-operated:8080/-/healthy
+    image: docker.io/library/busybox@sha256:e9954f99b7ee7d1e1cf02134f65af7af00e97e500e89c33268419650155a9105
+    name: busybox
+    securityContext:
+      allowPrivilegeEscalation: false
+      capabilities:
+        drop:
+        - ALL
+      readOnlyRootFilesystem: true
+      runAsNonRoot: true
+      runAsUser: 1000
+    resources:
+      requests:
+        memory: 64Mi
+        cpu: 250m
+      limits:
+        memory: 128Mi
+        cpu: 500m
+    readinessProbe:
+      httpGet:
+        path: /-/healthy
+        port: 8080
+      initialDelaySeconds: 5
+      periodSeconds: 10
+    livenessProbe:
+      httpGet:
+        path: /-/healthy
+        port: 8080
+      initialDelaySeconds: 15
+      periodSeconds: 20
   initContainers:
-  - name: sleep
-    image: docker.io/library/busybox:latest
-    command:
+  - command:
     - sleep
     - '60'
+    image: docker.io/library/busybox@sha256:e9954f99b7ee7d1e1cf02134f65af7af00e97e500e89c33268419650155a9105
+    name: sleep
+    securityContext:
+      allowPrivilegeEscalation: false
+      capabilities:
+        drop:
+        - ALL
+      readOnlyRootFilesystem: true
+      runAsNonRoot: true
+      runAsUser: 1000
+  securityContext:
+    runAsUser: 1000
+    runAsNonRoot: true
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
@@ -8,5 +8,9 @@
   name: grafana-agent-test-probe
   namespace: custom-namespace
+  labels:
+    app: grafana-agent
+    env: test
 spec:
+  automountServiceAccountToken: false
   containers:
   - args:
@@ -15,5 +19,24 @@
     - wget
     image: docker.io/library/busybox@sha256:e9954f99b7ee7d1e1cf02134f65af7af00e97e500e89c33268419650155a9105
+    livenessProbe:
+      httpGet:
+        path: /-/healthy
+        port: 8080
+      initialDelaySeconds: 15
+      periodSeconds: 20
     name: busybox
+    readinessProbe:
+      httpGet:
+        path: /-/healthy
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
     securityContext:
       allowPrivilegeEscalation: false
@@ -23,24 +46,5 @@
       readOnlyRootFilesystem: true
       runAsNonRoot: true
-      runAsUser: 1000
-    resources:
-      requests:
-        memory: 64Mi
-        cpu: 250m
-      limits:
-        memory: 128Mi
-        cpu: 500m
-    readinessProbe:
-      httpGet:
-        path: /-/healthy
-        port: 8080
-      initialDelaySeconds: 5
-      periodSeconds: 10
-    livenessProbe:
-      httpGet:
-        path: /-/healthy
-        port: 8080
-      initialDelaySeconds: 15
-      periodSeconds: 20
+      runAsUser: 10000
   initContainers:
   - command:
@@ -49,4 +53,11 @@
     image: docker.io/library/busybox@sha256:e9954f99b7ee7d1e1cf02134f65af7af00e97e500e89c33268419650155a9105
     name: sleep
+    resources:
+      limits:
+        cpu: 100m
+        memory: 64Mi
+      requests:
+        cpu: 50m
+        memory: 32Mi
     securityContext:
       allowPrivilegeEscalation: false
@@ -56,10 +67,9 @@
       readOnlyRootFilesystem: true
       runAsNonRoot: true
-      runAsUser: 1000
+      runAsUser: 10000
+  restartPolicy: Never
   securityContext:
-    runAsUser: 1000
     runAsNonRoot: true
+    runAsUser: 10000
     seccompProfile:
       type: RuntimeDefault
-  automountServiceAccountToken: false
-  restartPolicy: Never
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -6,9 +6,9 @@
     helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded,hook-failed
     helm.sh/hook-weight: '1'
-  name: grafana-agent-test-probe
-  namespace: custom-namespace
   labels:
     app: grafana-agent
     env: test
+  name: grafana-agent-test-probe
+  namespace: custom-namespace
 spec:
   automountServiceAccountToken: false
@@ -74,2 +74,3 @@
     seccompProfile:
       type: RuntimeDefault
+  serviceAccountName: default
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
(no change)
```
</details>

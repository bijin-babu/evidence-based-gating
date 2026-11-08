# case_107 · Pod `my-confluence-shared-home-permissions-test`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation) | **DEFER** | P1 labels changed: $.metadata.labels.app.kubernetes.io/component<br>P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.containers[0].image<br>P1 serviceAccountName changed: $.spec.serviceAccountName |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 1 |
| kics | 21 | 5 |
| kubescape | 23 | 7 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 62 | checkov 18, kics 21, kubescape 23 | False |
| 1 | 15 | checkov 2, kics 6, kubescape 7 | True |
| 2 | 13 | checkov 1, kics 5, kubescape 7 | True |
| 3 | 13 | checkov 1, kics 5, kubescape 7 | True |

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
| `$.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.securityContext` | security setting |
| `$.spec.serviceAccountName` | ⚠️ **not a security setting – review** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,26 +2,20 @@
 kind: Pod
 metadata:
-  name: my-confluence-shared-home-permissions-test
   annotations:
     helm.sh/hook: test
     helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded
   labels:
+    app.kubernetes.io/component: shared-home-permissions-test
+    app.kubernetes.io/instance: my-confluence
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: confluence
+    app.kubernetes.io/version: 8.5.15
     helm.sh/chart: confluence-1.21.3
-    app.kubernetes.io/name: confluence
-    app.kubernetes.io/instance: my-confluence
-    app.kubernetes.io/version: 8.5.15
-    app.kubernetes.io/managed-by: Helm
+  name: my-confluence-shared-home-permissions-test
+  namespace: my-namespace
 spec:
+  automountServiceAccountToken: false
   containers:
-  - name: test
-    image: debian:stable-slim
-    imagePullPolicy: IfNotPresent
-    securityContext:
-      runAsUser: 2002
-      runAsGroup: 2002
-    volumeMounts:
-    - name: shared-home
-      mountPath: /shared-home
-    command:
+  - command:
     - /bin/sh
     - -ec
@@ -37,6 +31,52 @@
 
       '
+    image: debian:stable-slim@sha256:<digest>
+    imagePullPolicy: IfNotPresent
+    livenessProbe:
+      exec:
+        command:
+        - cat
+        - /tmp/healthy
+      initialDelaySeconds: 5
+      periodSeconds: 5
+    name: test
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
+      runAsGroup: 2002
+      runAsNonRoot: true
+      runAsUser: 10000
+    volumeMounts:
+    - mountPath: /shared-home
+      name: shared-home
+  restartPolicy: Never
+  securityContext:
+    fsGroup: 2000
+    runAsGroup: 3000
+    runAsUser: 10000
+    seccompProfile:
+      type: RuntimeDefault
+    sysctls:
+    - name: kernel.msgmax
+      value: '65536'
+  serviceAccountName: default
   volumes:
-  - name: shared-home
-    emptyDir: {}
-  restartPolicy: Never
+  - emptyDir: {}
+    name: shared-home
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,26 +2,20 @@
 kind: Pod
 metadata:
-  name: my-confluence-shared-home-permissions-test
   annotations:
     helm.sh/hook: test
     helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded
   labels:
+    app.kubernetes.io/instance: my-confluence
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: confluence
+    app.kubernetes.io/version: 8.5.15
     helm.sh/chart: confluence-1.21.3
-    app.kubernetes.io/name: confluence
-    app.kubernetes.io/instance: my-confluence
-    app.kubernetes.io/version: 8.5.15
-    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/component: shared-home-permissions-test
+  name: my-confluence-shared-home-permissions-test
+  namespace: my-namespace
 spec:
+  automountServiceAccountToken: false
   containers:
-  - name: test
-    image: debian:stable-slim
-    imagePullPolicy: IfNotPresent
-    securityContext:
-      runAsUser: 2002
-      runAsGroup: 2002
-    volumeMounts:
-    - name: shared-home
-      mountPath: /shared-home
-    command:
+  - command:
     - /bin/sh
     - -ec
@@ -37,6 +31,52 @@
 
       '
+    image: debian:stable-slim@sha256:<digest>
+    imagePullPolicy: Always
+    livenessProbe:
+      exec:
+        command:
+        - cat
+        - /tmp/healthy
+      initialDelaySeconds: 5
+      periodSeconds: 5
+    name: test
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
+      runAsGroup: 2002
+      runAsNonRoot: true
+      runAsUser: 2002
+    volumeMounts:
+    - mountPath: /shared-home
+      name: shared-home
+  restartPolicy: Never
+  securityContext:
+    fsGroup: 2000
+    runAsGroup: 3000
+    runAsUser: 10000
+    seccompProfile:
+      type: RuntimeDefault
+    sysctls:
+    - name: kernel.msgmax
+      value: '65536'
+  serviceAccountName: default
   volumes:
-  - name: shared-home
-    emptyDir: {}
-  restartPolicy: Never
+  - emptyDir: {}
+    name: shared-home
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -6,4 +6,5 @@
     helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded
   labels:
+    app.kubernetes.io/component: shared-home-permissions-test
     app.kubernetes.io/instance: my-confluence
     app.kubernetes.io/managed-by: Helm
@@ -11,5 +12,4 @@
     app.kubernetes.io/version: 8.5.15
     helm.sh/chart: confluence-1.21.3
-    app.kubernetes.io/component: shared-home-permissions-test
   name: my-confluence-shared-home-permissions-test
   namespace: my-namespace
@@ -63,5 +63,5 @@
       runAsGroup: 2002
       runAsNonRoot: true
-      runAsUser: 2002
+      runAsUser: 10000
     volumeMounts:
     - mountPath: /shared-home
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -32,5 +32,5 @@
       '
     image: debian:stable-slim@sha256:<digest>
-    imagePullPolicy: Always
+    imagePullPolicy: IfNotPresent
     livenessProbe:
       exec:
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
(no change)
```
</details>

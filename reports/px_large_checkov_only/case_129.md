# case_129 · Pod `my-jira-shared-home-permissions-test`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.containers[0].image |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 18 | checkov 18 | False |
| 1 | 2 | checkov 2 | True |
| 2 | 1 | checkov 1 | True |
| 3 | 1 | checkov 1 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.automountServiceAccountToken` | security setting |
| `$.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.containers[0].livenessProbe` | security setting |
| `$.spec.containers[0].readinessProbe` | security setting |
| `$.spec.containers[0].resources` | security setting |
| `$.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,26 +2,19 @@
 kind: Pod
 metadata:
-  name: my-jira-shared-home-permissions-test
   annotations:
     helm.sh/hook: test
     helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded
   labels:
+    app.kubernetes.io/instance: my-jira
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: jira
+    app.kubernetes.io/version: 9.12.13
     helm.sh/chart: jira-1.21.3
-    app.kubernetes.io/name: jira
-    app.kubernetes.io/instance: my-jira
-    app.kubernetes.io/version: 9.12.13
-    app.kubernetes.io/managed-by: Helm
+  name: my-jira-shared-home-permissions-test
+  namespace: my-namespace
 spec:
+  automountServiceAccountToken: false
   containers:
-  - name: test
-    image: debian:stable-slim
-    imagePullPolicy: IfNotPresent
-    securityContext:
-      runAsUser: 2001
-      runAsGroup: 2001
-    volumeMounts:
-    - name: shared-home
-      mountPath: /shared-home
-    command:
+  - command:
     - /bin/sh
     - -ec
@@ -37,6 +30,45 @@
 
       '
+    image: debian:stable-slim@sha256:<image-digest>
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
+      runAsGroup: 2001
+      runAsUser: 10001
+    volumeMounts:
+    - mountPath: /shared-home
+      name: shared-home
+  restartPolicy: Never
+  securityContext:
+    runAsUser: 10001
+    seccompProfile:
+      type: RuntimeDefault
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
@@ -2,26 +2,18 @@
 kind: Pod
 metadata:
-  name: my-jira-shared-home-permissions-test
   annotations:
     helm.sh/hook: test
     helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded
   labels:
+    app.kubernetes.io/instance: my-jira
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: jira
+    app.kubernetes.io/version: 9.12.13
     helm.sh/chart: jira-1.21.3
-    app.kubernetes.io/name: jira
-    app.kubernetes.io/instance: my-jira
-    app.kubernetes.io/version: 9.12.13
-    app.kubernetes.io/managed-by: Helm
+  name: my-jira-shared-home-permissions-test
+  namespace: my-namespace
 spec:
   containers:
-  - name: test
-    image: debian:stable-slim
-    imagePullPolicy: IfNotPresent
-    securityContext:
-      runAsUser: 2001
-      runAsGroup: 2001
-    volumeMounts:
-    - name: shared-home
-      mountPath: /shared-home
-    command:
+  - command:
     - /bin/sh
     - -ec
@@ -37,6 +29,46 @@
 
       '
+    image: debian:stable-slim@sha256:<image-digest>
+    imagePullPolicy: Always
+    name: test
+    securityContext:
+      runAsGroup: 2001
+      runAsUser: 2001
+      readOnlyRootFilesystem: true
+      capabilities:
+        drop:
+        - ALL
+      allowPrivilegeEscalation: false
+    volumeMounts:
+    - mountPath: /shared-home
+      name: shared-home
+    resources:
+      requests:
+        cpu: 100m
+        memory: 128Mi
+      limits:
+        cpu: 500m
+        memory: 256Mi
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
+  restartPolicy: Never
   volumes:
-  - name: shared-home
-    emptyDir: {}
-  restartPolicy: Never
+  - emptyDir: {}
+    name: shared-home
+  automountServiceAccountToken: false
+  securityContext:
+    runAsUser: 10001
+    seccompProfile:
+      type: RuntimeDefault
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -14,4 +14,5 @@
   namespace: my-namespace
 spec:
+  automountServiceAccountToken: false
   containers:
   - command:
@@ -31,23 +32,4 @@
     image: debian:stable-slim@sha256:<image-digest>
     imagePullPolicy: Always
-    name: test
-    securityContext:
-      runAsGroup: 2001
-      runAsUser: 2001
-      readOnlyRootFilesystem: true
-      capabilities:
-        drop:
-        - ALL
-      allowPrivilegeEscalation: false
-    volumeMounts:
-    - mountPath: /shared-home
-      name: shared-home
-    resources:
-      requests:
-        cpu: 100m
-        memory: 128Mi
-      limits:
-        cpu: 500m
-        memory: 256Mi
     livenessProbe:
       exec:
@@ -57,4 +39,5 @@
       initialDelaySeconds: 5
       periodSeconds: 5
+    name: test
     readinessProbe:
       exec:
@@ -64,11 +47,28 @@
       initialDelaySeconds: 5
       periodSeconds: 5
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
+      runAsGroup: 2001
+      runAsUser: 10001
+    volumeMounts:
+    - mountPath: /shared-home
+      name: shared-home
   restartPolicy: Never
-  volumes:
-  - emptyDir: {}
-    name: shared-home
-  automountServiceAccountToken: false
   securityContext:
     runAsUser: 10001
     seccompProfile:
       type: RuntimeDefault
+  volumes:
+  - emptyDir: {}
+    name: shared-home
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>

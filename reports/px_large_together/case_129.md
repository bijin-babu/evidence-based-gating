# case_129 · Pod `my-jira-shared-home-permissions-test`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.containers[0].image<br>P1 serviceAccountName changed: $.spec.serviceAccountName |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 1 |
| kics | 21 | 4 |
| kubescape | 23 | 7 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 62 | checkov 18, kics 21, kubescape 23 | False |
| 1 | 18 | checkov 2, kics 7, kubescape 9 | True |
| 2 | 15 | checkov 1, kics 5, kubescape 9 | True |
| 3 | 12 | checkov 1, kics 4, kubescape 7 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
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
| `$.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.securityContext` | security setting |
| `$.spec.serviceAccountName` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,26 +2,20 @@
 kind: Pod
 metadata:
-  name: my-jira-shared-home-permissions-test
   annotations:
     helm.sh/hook: test
     helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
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
+  namespace: custom-namespace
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
@@ -37,6 +31,48 @@
 
       '
+    image: debian:stable-slim@sha256:<IMAGE_DIGEST>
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
+      runAsGroup: 2001
+      runAsNonRoot: true
+      runAsUser: 10001
+    volumeMounts:
+    - mountPath: /shared-home
+      name: shared-home
+  restartPolicy: Never
+  securityContext:
+    runAsNonRoot: true
+    runAsUser: 10001
+    seccompProfile:
+      type: RuntimeDefault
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
@@ -2,26 +2,19 @@
 kind: Pod
 metadata:
-  name: my-jira-shared-home-permissions-test
   annotations:
     helm.sh/hook: test
     helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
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
+  namespace: custom-namespace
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
@@ -37,6 +30,46 @@
 
       '
+    image: debian:stable-slim@sha256:<IMAGE_DIGEST>
+    imagePullPolicy: Always
+    name: test
+    securityContext:
+      runAsGroup: 2001
+      runAsUser: 2001
+      runAsNonRoot: true
+      allowPrivilegeEscalation: false
+      readOnlyRootFilesystem: true
+      capabilities:
+        drop:
+        - ALL
+    volumeMounts:
+    - mountPath: /shared-home
+      name: shared-home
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
+  restartPolicy: Never
   volumes:
-  - name: shared-home
-    emptyDir: {}
-  restartPolicy: Never
+  - emptyDir: {}
+    name: shared-home
+  securityContext:
+    runAsUser: 10001
+    runAsNonRoot: true
+  automountServiceAccountToken: false
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -15,4 +15,5 @@
   namespace: custom-namespace
 spec:
+  automountServiceAccountToken: false
   containers:
   - command:
@@ -32,24 +33,4 @@
     image: debian:stable-slim@sha256:<IMAGE_DIGEST>
     imagePullPolicy: Always
-    name: test
-    securityContext:
-      runAsGroup: 2001
-      runAsUser: 2001
-      runAsNonRoot: true
-      allowPrivilegeEscalation: false
-      readOnlyRootFilesystem: true
-      capabilities:
-        drop:
-        - ALL
-    volumeMounts:
-    - mountPath: /shared-home
-      name: shared-home
-    resources:
-      requests:
-        memory: 64Mi
-        cpu: 250m
-      limits:
-        memory: 128Mi
-        cpu: 500m
     livenessProbe:
       exec:
@@ -59,4 +40,5 @@
       initialDelaySeconds: 5
       periodSeconds: 5
+    name: test
     readinessProbe:
       exec:
@@ -66,10 +48,29 @@
       initialDelaySeconds: 5
       periodSeconds: 5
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
+      runAsGroup: 2001
+      runAsNonRoot: true
+      runAsUser: 10001
+    volumeMounts:
+    - mountPath: /shared-home
+      name: shared-home
   restartPolicy: Never
+  securityContext:
+    runAsNonRoot: true
+    runAsUser: 10001
+  serviceAccountName: default
   volumes:
   - emptyDir: {}
     name: shared-home
-  securityContext:
-    runAsUser: 10001
-    runAsNonRoot: true
-  automountServiceAccountToken: false
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -71,4 +71,6 @@
     runAsNonRoot: true
     runAsUser: 10001
+    seccompProfile:
+      type: RuntimeDefault
   serviceAccountName: default
   volumes:
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
(no change)
```
</details>

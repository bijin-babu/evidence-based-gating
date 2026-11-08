# case_107 · Pod `my-confluence-shared-home-permissions-test`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.containers[0].image |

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
| `$.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,26 +2,18 @@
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
+  name: my-confluence-shared-home-permissions-test
+  namespace: my-namespace
 spec:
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
@@ -37,6 +29,46 @@
 
       '
+    image: debian@sha256:d64d3505b0difwh8e9a06556e980f8df9a8f87f53e3217239ffc9f139813003e
+    imagePullPolicy: Always
+    name: test
+    securityContext:
+      runAsGroup: 2002
+      runAsUser: 2002
+      capabilities:
+        drop:
+        - ALL
+      readOnlyRootFilesystem: true
+      allowPrivilegeEscalation: false
+    volumeMounts:
+    - mountPath: /shared-home
+      name: shared-home
+    resources:
+      requests:
+        cpu: 100m
+        memory: 128Mi
+      limits:
+        cpu: 200m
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

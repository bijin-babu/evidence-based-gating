# case_034 · Pod `my-confluence-application-status-test`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 container command/args changed: $.spec.containers[0].command[2]<br>P1 container image changed: $.spec.containers[0].image |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.automountServiceAccountToken` | security setting |
| `$.spec.containers[0].command[2]` | ⚠️ **not a security setting – blocks gate v2** |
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
@@ -2,22 +2,24 @@
 kind: Pod
 metadata:
-  name: my-confluence-application-status-test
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
+  name: my-confluence-application-status-test
+  namespace: my-namespace
 spec:
+  automountServiceAccountToken: false
+  securityContext:
+    runAsNonRoot: true
+    runAsUser: 1000
+    seccompProfile:
+      type: RuntimeDefault
   containers:
-  - name: test
-    image: alpine:latest
-    env:
-    - name: STATUS_URL
-      value: http://my-confluence:80/status
-    command:
+  - command:
     - /bin/sh
     - -ec
@@ -28,6 +30,40 @@
       echo "Verifying application state is RUNNING or FIRST_RUN: $STATUS"
 
-      echo $STATUS | jq -e ''.state|test("RUNNING|FIRST_RUN")''
+      echo $STATUS | jq -e ''''.state|test("RUNNING|FIRST_RUN")''''
 
       '
+    env:
+    - name: STATUS_URL
+      value: http://my-confluence:80/status
+    image: alpine:3.17@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+    name: test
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
+        cpu: 100m
+        memory: 128Mi
+      limits:
+        cpu: 200m
+        memory: 256Mi
+    readinessProbe:
+      exec:
+        command:
+        - cat
+        - /tmp/healthy
+      initialDelaySeconds: 5
+      periodSeconds: 5
+    livenessProbe:
+      exec:
+        command:
+        - cat
+        - /tmp/alive
+      initialDelaySeconds: 5
+      periodSeconds: 5
   restartPolicy: Never
```

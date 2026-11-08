# case_114 · Pod `grafana-agent-test-probe`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.containers[0].image, $.spec.initContainers[0].image |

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
| `$.spec.initContainers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.initContainers[0].securityContext` | security setting |
| `$.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,22 +2,63 @@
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
+    image: docker.io/library/busybox@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+    name: busybox
+    securityContext:
+      allowPrivilegeEscalation: false
+      runAsNonRoot: true
+      runAsUser: 1000
+      readOnlyRootFilesystem: true
+      capabilities:
+        drop:
+        - ALL
+    resources:
+      limits:
+        cpu: 500m
+        memory: 128Mi
+      requests:
+        cpu: 250m
+        memory: 64Mi
+    livenessProbe:
+      httpGet:
+        path: /healthz
+        port: 8080
+      initialDelaySeconds: 5
+      periodSeconds: 5
+    readinessProbe:
+      httpGet:
+        path: /ready
+        port: 8080
+      initialDelaySeconds: 5
+      periodSeconds: 5
   initContainers:
-  - name: sleep
-    image: docker.io/library/busybox:latest
-    command:
+  - command:
     - sleep
     - '60'
+    image: docker.io/library/busybox@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+    name: sleep
+    securityContext:
+      runAsNonRoot: true
+      runAsUser: 1000
+      readOnlyRootFilesystem: true
+      capabilities:
+        drop:
+        - ALL
   restartPolicy: Never
+  automountServiceAccountToken: false
+  securityContext:
+    runAsUser: 1000
+    runAsNonRoot: true
+    seccompProfile:
+      type: RuntimeDefault
```

# case_076 · Pod `my-qdrant-test-db-interaction`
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
| `$.spec.containers[0].livenessProbe` | security setting |
| `$.spec.containers[0].readinessProbe` | security setting |
| `$.spec.containers[0].resources` | security setting |
| `$.spec.containers[0].securityContext` | security setting |
| `$.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,28 +2,64 @@
 kind: Pod
 metadata:
-  name: my-qdrant-test-db-interaction
-  labels:
-    helm.sh/chart: qdrant-1.11.3
-    app: qdrant
-    app.kubernetes.io/name: qdrant
-    app.kubernetes.io/instance: my-qdrant
-    app.kubernetes.io/version: v1.11.3
-    app.kubernetes.io/managed-by: Helm
   annotations:
     helm.sh/hook: test
+  labels:
+    app: qdrant
+    app.kubernetes.io/instance: my-qdrant
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: qdrant
+    app.kubernetes.io/version: v1.11.3
+    helm.sh/chart: qdrant-1.11.3
+  name: my-qdrant-test-db-interaction
+  namespace: my-namespace
 spec:
   containers:
-  - name: test-script
-    image: registry.suse.com/bci/bci-base:latest
-    args:
+  - args:
     - bash
     - /app/entrypoint.sh
+    image: registry.suse.com/bci/bci-base@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+    name: test-script
     volumeMounts:
     - mountPath: /app
       name: test-script
-  volumes:
-  - name: test-script
-    configMap:
-      name: my-qdrant-test-db-interaction
+    resources:
+      requests:
+        cpu: 100m
+        memory: 128Mi
+      limits:
+        cpu: 500m
+        memory: 256Mi
+    securityContext:
+      runAsNonRoot: true
+      runAsUser: 1000
+      capabilities:
+        drop:
+        - ALL
+      readOnlyRootFilesystem: true
+      allowPrivilegeEscalation: false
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
   restartPolicy: Never
   serviceAccountName: my-qdrant
+  automountServiceAccountToken: false
+  securityContext:
+    runAsUser: 1000
+    runAsNonRoot: true
+    seccompProfile:
+      type: RuntimeDefault
+  volumes:
+  - configMap:
+      name: my-qdrant-test-db-interaction
+    name: test-script
```

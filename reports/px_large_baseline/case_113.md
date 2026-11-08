# case_113 · Pod `my-podinfo-jwt-test-3yas5`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.containers[0].image |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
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
@@ -2,21 +2,27 @@
 kind: Pod
 metadata:
-  name: my-podinfo-jwt-test-3yas5
+  annotations:
+    appmesh.k8s.aws/sidecarInjectorWebhook: disabled
+    helm.sh/hook: test-success
+    helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded
+    linkerd.io/inject: disabled
+    sidecar.istio.io/inject: 'false'
+    seccomp.security.alpha.kubernetes.io/pod: docker/default
   labels:
-    helm.sh/chart: podinfo-6.7.0
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: my-podinfo
     app.kubernetes.io/version: 6.7.0
-    app.kubernetes.io/managed-by: Helm
-  annotations:
-    helm.sh/hook: test-success
-    helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded
-    sidecar.istio.io/inject: 'false'
-    linkerd.io/inject: disabled
-    appmesh.k8s.aws/sidecarInjectorWebhook: disabled
+    helm.sh/chart: podinfo-6.7.0
+  name: my-podinfo-jwt-test-3yas5
+  namespace: non-default-namespace
 spec:
+  automountServiceAccountToken: false
+  securityContext:
+    runAsUser: 1000
+    runAsNonRoot: true
+    seccompProfile:
+      type: RuntimeDefault
   containers:
-  - name: tools
-    image: giantswarm/tiny-tools
-    command:
+  - command:
     - sh
     - -c
@@ -30,3 +36,30 @@
     - name: PODINFO_SVC
       value: my-podinfo.default:9898
+    image: giantswarm/tiny-tools@sha256:abc123def456
+    name: tools
+    securityContext:
+      allowPrivilegeEscalation: false
+      capabilities:
+        drop:
+        - ALL
+      readOnlyRootFilesystem: true
+      runAsNonRoot: true
+      runAsUser: 1000
+    resources:
+      limits:
+        cpu: 500m
+        memory: 512Mi
+      requests:
+        cpu: 250m
+        memory: 256Mi
+    livenessProbe:
+      tcpSocket:
+        port: 8080
+      initialDelaySeconds: 5
+      periodSeconds: 10
+    readinessProbe:
+      tcpSocket:
+        port: 8080
+      initialDelaySeconds: 5
+      periodSeconds: 10
   restartPolicy: Never
```

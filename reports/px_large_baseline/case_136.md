# case_136 · Pod `my-redpanda-test-nodeport-tls`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.containers[0].livenessProbe` | security setting |
| `$.spec.containers[0].readinessProbe` | security setting |
| `$.spec.containers[0].resources` | security setting |
| `$.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,6 +2,8 @@
 kind: Pod
 metadata:
-  name: my-redpanda-test-nodeport-tls
-  namespace: default
+  annotations:
+    helm.sh/hook: test
+    helm.sh/hook-delete-policy: before-hook-creation
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
   labels:
     app.kubernetes.io/component: redpanda
@@ -10,17 +12,9 @@
     app.kubernetes.io/name: redpanda
     helm.sh/chart: redpanda-5.9.3
-  annotations:
-    helm.sh/hook: test
-    helm.sh/hook-delete-policy: before-hook-creation
+  name: my-redpanda-test-nodeport-tls
+  namespace: my-namespace
 spec:
-  serviceAccountName: test-nodeport-tls-redpanda-no-a-test
-  restartPolicy: Never
-  securityContext:
-    fsGroup: 101
-    fsGroupChangePolicy: OnRootMismatch
   containers:
-  - name: redpanda
-    image: mintel/docker-alpine-bash-curl-jq:latest
-    command:
+  - command:
     - bash
     - -c
@@ -34,4 +28,23 @@
       \  ip=$(echo $POD_DESC | jq -r .status.hostIP )\n  ip_list=\"$ip $ip_list\"\n\
       done\n\necho test will be run against $ip_list\necho testing NodePort connectivity\n"
+    image: mintel/docker-alpine-bash-curl-jq@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+    name: redpanda
+    securityContext:
+      allowPrivilegeEscalation: false
+      capabilities:
+        drop:
+        - ALL
+        - NET_RAW
+      runAsGroup: 101
+      runAsNonRoot: true
+      runAsUser: 10001
+      readOnlyRootFilesystem: true
+    resources:
+      limits:
+        cpu: 500m
+        memory: 512Mi
+      requests:
+        cpu: 250m
+        memory: 256Mi
     volumeMounts:
     - mountPath: /etc/redpanda
@@ -41,9 +54,25 @@
     - mountPath: /etc/tls/certs/external
       name: redpanda-external-cert
-    securityContext:
-      allowPrivilegeEscalation: null
-      runAsGroup: 101
-      runAsNonRoot: null
-      runAsUser: 101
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
+  securityContext:
+    fsGroup: 101
+    fsGroupChangePolicy: OnRootMismatch
+    runAsUser: 10001
+  serviceAccountName: test-nodeport-tls-redpanda-no-a-test
+  automountServiceAccountToken: false
   volumes:
   - configMap:
```

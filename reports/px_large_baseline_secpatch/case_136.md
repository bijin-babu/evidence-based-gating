# case_136 · Pod `my-redpanda-test-nodeport-tls`
*px_large_baseline_secpatch · proposed repair from px_large_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container redpanda: securityContext
- container redpanda: resources
- container redpanda: livenessProbe
- container redpanda: readinessProbe
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (3):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.automountServiceAccountToken`
- `$.spec.containers[0].image`

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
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
@@ -13,4 +13,5 @@
     helm.sh/hook: test
     helm.sh/hook-delete-policy: before-hook-creation
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
 spec:
   serviceAccountName: test-nodeport-tls-redpanda-no-a-test
@@ -19,4 +20,5 @@
     fsGroup: 101
     fsGroupChangePolicy: OnRootMismatch
+    runAsUser: 10001
   containers:
   - name: redpanda
@@ -42,8 +44,34 @@
       name: redpanda-external-cert
     securityContext:
-      allowPrivilegeEscalation: null
+      allowPrivilegeEscalation: false
+      capabilities:
+        drop:
+        - ALL
+        - NET_RAW
       runAsGroup: 101
-      runAsNonRoot: null
-      runAsUser: 101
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
   volumes:
   - configMap:
```

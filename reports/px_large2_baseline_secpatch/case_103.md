# case_103 · Pod `my-nats-test-request-reply`
*px_large2_baseline_secpatch · proposed repair from px_large2_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container nats-box: securityContext
- container nats-box: resources
- container nats-box: livenessProbe
- container nats-box: readinessProbe
- container nats-box: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (1):** review these by hand if they are needed

- `$.metadata.namespace`

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.automountServiceAccountToken` | security setting |
| `$.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.containers[0].livenessProbe` | security setting |
| `$.spec.containers[0].readinessProbe` | security setting |
| `$.spec.containers[0].resources` | security setting |
| `$.spec.containers[0].securityContext` | security setting |
| `$.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -5,4 +5,5 @@
     helm.sh/hook: test
     helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
   labels:
     app.kubernetes.io/component: test-request-reply
@@ -33,4 +34,36 @@
     - mountPath: /etc/nats-contexts
       name: contexts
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
+        memory: 64Mi
+        cpu: 250m
+      limits:
+        memory: 128Mi
+        cpu: 500m
+    livenessProbe:
+      exec:
+        command:
+        - sh
+        - -c
+        - nats status | grep -q connected
+      initialDelaySeconds: 10
+      periodSeconds: 5
+    readinessProbe:
+      exec:
+        command:
+        - sh
+        - -c
+        - nats status | grep -q connected
+      initialDelaySeconds: 10
+      periodSeconds: 5
+    imagePullPolicy: Always
   enableServiceLinks: false
   restartPolicy: Never
@@ -39,2 +72,8 @@
     secret:
       secretName: my-nats-box-contexts
+  securityContext:
+    runAsNonRoot: true
+    runAsUser: 1000
+    seccompProfile:
+      type: RuntimeDefault
+  automountServiceAccountToken: false
```

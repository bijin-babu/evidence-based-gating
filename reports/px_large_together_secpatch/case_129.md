# case_129 · Pod `my-jira-shared-home-permissions-test`
*px_large_together_secpatch · proposed repair from px_large_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container test: securityContext
- container test: resources
- container test: livenessProbe
- container test: readinessProbe
- container test: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (2):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.serviceAccountName`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 1 |
| kics | 21 | 4 |
| kubescape | 23 | 7 |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.automountServiceAccountToken` | security setting |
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

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -6,4 +6,5 @@
     helm.sh/hook: test
     helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
   labels:
     helm.sh/chart: jira-1.21.3
@@ -16,8 +17,14 @@
   - name: test
     image: debian:stable-slim
-    imagePullPolicy: IfNotPresent
+    imagePullPolicy: Always
     securityContext:
-      runAsUser: 2001
+      allowPrivilegeEscalation: false
+      capabilities:
+        drop:
+        - ALL
+      readOnlyRootFilesystem: true
       runAsGroup: 2001
+      runAsNonRoot: true
+      runAsUser: 10001
     volumeMounts:
     - name: shared-home
@@ -37,6 +44,33 @@
 
       '
+    resources:
+      limits:
+        cpu: 500m
+        memory: 128Mi
+      requests:
+        cpu: 250m
+        memory: 64Mi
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
   - name: shared-home
     emptyDir: {}
   restartPolicy: Never
+  securityContext:
+    runAsNonRoot: true
+    runAsUser: 10001
+    seccompProfile:
+      type: RuntimeDefault
+  automountServiceAccountToken: false
```

# case_076 · Pod `my-qdrant-test-db-interaction`
*px_large_together_secpatch · proposed repair from px_large_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container test-script: securityContext
- container test-script: resources
- container test-script: livenessProbe
- container test-script: readinessProbe
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (2):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.containers[0].image`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 20 | 1 |
| kics | 21 | 4 |
| kubescape | 23 | 8 |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.automountServiceAccountToken` | security setting |
| `$.spec.containers[0].livenessProbe` | security setting |
| `$.spec.containers[0].readinessProbe` | security setting |
| `$.spec.containers[0].resources` | security setting |
| `$.spec.containers[0].securityContext` | security setting |
| `$.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -12,4 +12,5 @@
   annotations:
     helm.sh/hook: test
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
 spec:
   containers:
@@ -22,4 +23,35 @@
     - mountPath: /app
       name: test-script
+    securityContext:
+      allowPrivilegeEscalation: false
+      capabilities:
+        drop:
+        - ALL
+      readOnlyRootFilesystem: true
+      runAsNonRoot: true
+      runAsUser: 10000
+      seccompProfile:
+        type: RuntimeDefault
+    resources:
+      limits:
+        cpu: 200m
+        memory: 256Mi
+      requests:
+        cpu: 100m
+        memory: 128Mi
+    livenessProbe:
+      exec:
+        command:
+        - cat
+        - /tmp/healthy
+      initialDelaySeconds: 15
+      periodSeconds: 20
+    readinessProbe:
+      exec:
+        command:
+        - cat
+        - /tmp/healthy
+      initialDelaySeconds: 5
+      periodSeconds: 5
   volumes:
   - name: test-script
@@ -28,2 +60,5 @@
   restartPolicy: Never
   serviceAccountName: my-qdrant
+  securityContext:
+    runAsUser: 10000
+  automountServiceAccountToken: false
```

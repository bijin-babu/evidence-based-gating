# case_113 · Pod `my-vpa-test-create-vpa`
*px_large2_together_secpatch · proposed repair from px_large2_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container test: securityContext
- container test: resources
- container test: livenessProbe
- container test: readinessProbe
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (3):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.automountServiceAccountToken`
- `$.spec.containers[0].image`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 12 | 1 |
| kics | 14 | 4 |
| kubescape | 23 | 9 |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.containers[0].livenessProbe` | security setting |
| `$.spec.containers[0].readinessProbe` | security setting |
| `$.spec.containers[0].resources` | security setting |
| `$.spec.containers[0].securityContext.seccompProfile` | security setting |
| `$.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -13,4 +13,5 @@
     helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded
     helm.sh/hook-weight: '20'
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
 spec:
   serviceAccountName: my-vpa-test
@@ -25,4 +26,6 @@
       runAsNonRoot: true
       runAsUser: 10324
+      seccompProfile:
+        type: RuntimeDefault
     image: bitnami/kubectl:1.31
     imagePullPolicy: Always
@@ -36,3 +39,28 @@
       \    name:       my-app\n  updatePolicy:\n    updateMode: \"Off\"\nEOF\n\nkubectl\
       \ -n default describe vpa test-vpa\nkubectl -n default delete vpa test-vpa\n"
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
   restartPolicy: Never
+  securityContext:
+    runAsNonRoot: true
+    seccompProfile:
+      type: RuntimeDefault
```

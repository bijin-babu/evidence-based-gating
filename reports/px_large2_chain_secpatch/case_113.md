# case_113 · Pod `my-vpa-test-create-vpa`
*px_large2_chain_secpatch · proposed repair from px_large2_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container test: securityContext
- container test: resources
- container test: livenessProbe
- container test: readinessProbe
- annotation container.apparmor.security.beta.kubernetes.io/test
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (5):** review these by hand if they are needed

- `$.metadata.labels.app.kubernetes.io/component`
- `$.metadata.namespace`
- `$.spec.automountServiceAccountToken`
- `$.spec.containers[0].args[1]`
- `$.spec.containers[0].image`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 12 | 1 |
| kics | 14 | 3 |
| kubescape | 23 | 8 |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations.container.apparmor.security.beta.kubernetes.io/test` | security setting |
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
@@ -13,4 +13,6 @@
     helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded
     helm.sh/hook-weight: '20'
+    container.apparmor.security.beta.kubernetes.io/test: runtime/default
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
 spec:
   serviceAccountName: my-vpa-test
@@ -25,4 +27,6 @@
       runAsNonRoot: true
       runAsUser: 10324
+      seccompProfile:
+        type: RuntimeDefault
     image: bitnami/kubectl:1.31
     imagePullPolicy: Always
@@ -36,3 +40,24 @@
       \    name:       my-app\n  updatePolicy:\n    updateMode: \"Off\"\nEOF\n\nkubectl\
       \ -n default describe vpa test-vpa\nkubectl -n default delete vpa test-vpa\n"
+    resources:
+      limits:
+        cpu: 500m
+        memory: 128Mi
+      requests:
+        cpu: 250m
+        memory: 64Mi
+    livenessProbe:
+      initialDelaySeconds: 5
+      periodSeconds: 10
+      tcpSocket:
+        port: 8080
+    readinessProbe:
+      initialDelaySeconds: 5
+      periodSeconds: 10
+      tcpSocket:
+        port: 8080
   restartPolicy: Never
+  securityContext:
+    fsGroup: 2000
+    runAsGroup: 3000
+    runAsUser: 1000
```

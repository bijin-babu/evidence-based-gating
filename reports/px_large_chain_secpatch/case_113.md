# case_113 · Pod `my-podinfo-jwt-test-3yas5`
*px_large_chain_secpatch · proposed repair from px_large_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container tools: securityContext
- container tools: resources
- container tools: livenessProbe
- container tools: readinessProbe
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (6):** review these by hand if they are needed

- `$.metadata.labels.app.kubernetes.io/component`
- `$.metadata.labels.app.kubernetes.io/instance`
- `$.metadata.namespace`
- `$.spec.containers[0].command[2]`
- `$.spec.containers[0].image`
- `$.spec.serviceAccountName`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 20 | 1 |
| kics | 22 | 4 |
| kubescape | 24 | 8 |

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
@@ -14,4 +14,5 @@
     linkerd.io/inject: disabled
     appmesh.k8s.aws/sidecarInjectorWebhook: disabled
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
 spec:
   containers:
@@ -30,3 +31,38 @@
     - name: PODINFO_SVC
       value: my-podinfo.default:9898
+    securityContext:
+      allowPrivilegeEscalation: false
+      capabilities:
+        drop:
+        - ALL
+      readOnlyRootFilesystem: true
+      runAsNonRoot: true
+      runAsUser: 10001
+    resources:
+      limits:
+        cpu: 500m
+        memory: 512Mi
+      requests:
+        cpu: 250m
+        memory: 256Mi
+    livenessProbe:
+      httpGet:
+        path: /healthz
+        port: 8080
+      initialDelaySeconds: 5
+      periodSeconds: 10
+    readinessProbe:
+      httpGet:
+        path: /ready
+        port: 8080
+      initialDelaySeconds: 5
+      periodSeconds: 10
   restartPolicy: Never
+  securityContext:
+    runAsNonRoot: true
+    runAsUser: 10001
+    seLinuxOptions:
+      level: s0
+    seccompProfile:
+      type: RuntimeDefault
+  automountServiceAccountToken: false
```

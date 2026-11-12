# case_064 · Pod `my-redpanda-test-kafka-nodelete`
*px_large_chain_secpatch · proposed repair from px_large_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (19):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.containers[0].command[4]`
- `$.spec.containers[0].env`
- `$.spec.containers[0].image`
- `$.spec.containers[0].imagePullPolicy`
- `$.spec.containers[0].livenessProbe`
- `$.spec.containers[0].name`
- `$.spec.containers[0].readinessProbe`
- `$.spec.containers[0].resources`
- `$.spec.containers[0].securityContext.allowPrivilegeEscalation`
- `$.spec.containers[0].securityContext.capabilities`
- `$.spec.containers[0].securityContext.readOnlyRootFilesystem`
- `$.spec.containers[0].securityContext.runAsGroup`
- `$.spec.containers[0].securityContext.runAsNonRoot`
- `$.spec.containers[0].securityContext.runAsUser`
- `$.spec.containers[0].volumeMounts`
- `$.spec.restartPolicy`
- `$.spec.serviceAccountName`
- `$.spec.volumes`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 17 | 1 |
| kics | 19 | 3 |
| kubescape | 23 | 9 |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.automountServiceAccountToken` | security setting |
| `$.spec.securityContext.fsGroup` | security setting |
| `$.spec.securityContext.fsGroupChangePolicy` | security setting |
| `$.spec.securityContext.runAsGroup` | security setting |
| `$.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -13,9 +13,11 @@
     helm.sh/hook: test
     helm.sh/hook-delete-policy: before-hook-creation
+    seccomp.security.alpha.kubernetes.io/pod: docker/default
 spec:
   restartPolicy: Never
   securityContext:
-    fsGroup: 101
-    fsGroupChangePolicy: OnRootMismatch
+    fsGroup: 2000
+    runAsGroup: 3000
+    runAsUser: 10000
   containers:
   - name: redpanda
@@ -147,2 +149,3 @@
       defaultMode: 288
       secretName: my-redpanda-external-cert
+  automountServiceAccountToken: false
```

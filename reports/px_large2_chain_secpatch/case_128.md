# case_128 · Deployment `my-airbyte-server`
*px_large2_chain_secpatch · proposed repair from px_large2_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: False |
| v2 (+ preservation, standard level) | **DEFER** | P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- annotation container.apparmor.security.beta.kubernetes.io/airbyte-server-container

**Skipped – proposed by the LLM but NOT applied (21):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.strategy.type`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers[0].envFrom`
- `$.spec.template.spec.containers[0].image`
- `$.spec.template.spec.containers[0].imagePullPolicy`
- `$.spec.template.spec.containers[0].livenessProbe`
- `$.spec.template.spec.containers[0].name`
- `$.spec.template.spec.containers[0].ports`
- `$.spec.template.spec.containers[0].readinessProbe`
- `$.spec.template.spec.containers[0].resources`
- `$.spec.template.spec.containers[0].securityContext`
- `$.spec.template.spec.containers[0].volumeMounts`
- `$.spec.template.spec.image`
- `$.spec.template.spec.imagePullPolicy`
- `$.spec.template.spec.livenessProbe`
- `$.spec.template.spec.name`
- `$.spec.template.spec.ports`
- `$.spec.template.spec.readinessProbe`
- `$.spec.template.spec.resources`
- `$.spec.template.spec.volumes`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 12 | 16 |
| kics | 14 | 3 |
| kubescape | 22 | 8 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.securityContext.capabilities` | security setting |
| `$.spec.template.spec.securityContext.fsGroup` | security setting |
| `$.spec.template.spec.securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -23,4 +23,6 @@
         app.kubernetes.io/name: server
         app.kubernetes.io/instance: my-airbyte
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/airbyte-server-container: runtime/default
     spec:
       serviceAccountName: airbyte-admin
@@ -276,4 +278,13 @@
         volumeMounts: null
       securityContext:
-        fsGroup: 1000
+        allowPrivilegeEscalation: false
+        capabilities:
+          drop:
+          - ALL
+        readOnlyRootFilesystem: true
+        runAsGroup: 1000
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       volumes: null
```

# case_061 · Deployment `strimzi-cluster-operator`
*px_large_chain_secpatch · proposed repair from px_large_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container strimzi-cluster-operator: securityContext
- container strimzi-cluster-operator: imagePullPolicy
- annotation container.apparmor.security.beta.kubernetes.io/strimzi-cluster-operator
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (26):** review these by hand if they are needed

- `$.metadata.labels.app.kubernetes.io/component`
- `$.metadata.labels.app.kubernetes.io/instance`
- `$.metadata.labels.app.kubernetes.io/managed-by`
- `$.metadata.labels.app.kubernetes.io/name`
- `$.metadata.labels.app.kubernetes.io/part-of`
- `$.metadata.labels.app.kubernetes.io/version`
- `$.metadata.labels.component`
- `$.metadata.namespace`
- `$.spec.selector.matchLabels.app.kubernetes.io/name`
- `$.spec.selector.matchLabels.name`
- `$.spec.template.metadata.labels.app.kubernetes.io/name`
- `$.spec.template.metadata.labels.name`
- `$.spec.template.spec.+ networkPolicy`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers[0].env[3].value`
- `$.spec.template.spec.containers[0].env[4].value`
- `$.spec.template.spec.containers[0].env[5].value`
- `$.spec.template.spec.containers[0].env[6].value`
- `$.spec.template.spec.containers[0].env[7].value`
- `$.spec.template.spec.containers[0].env[8].value`
- `$.spec.template.spec.containers[0].env[9].value`
- `$.spec.template.spec.containers[0].env[10].value`
- `$.spec.template.spec.containers[0].env[11].value`
- `$.spec.template.spec.containers[0].env[12].value`
- `$.spec.template.spec.containers[0].env[13].value`
- `$.spec.template.spec.containers[0].env[14].value`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 14 | 1 |
| kics | 16 | 3 |
| kubescape | 15 | 8 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -21,4 +21,7 @@
         name: strimzi-cluster-operator
         strimzi.io/kind: cluster-operator
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/strimzi-cluster-operator: runtime/default
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       serviceAccountName: strimzi-cluster-operator
@@ -138,2 +141,16 @@
             cpu: 200m
             memory: 384Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+        imagePullPolicy: Always
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
```

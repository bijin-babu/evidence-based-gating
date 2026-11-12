# case_149 · Job `upgrade-crds-my-vault-secrets-operator`
*px_large_baseline_secpatch · proposed repair from px_large_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- container pre-upgrade-crds: securityContext
- container pre-upgrade-crds: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/container

**Skipped – proposed by the LLM but NOT applied (3):** review these by hand if they are needed

- `$.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod`
- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -20,4 +20,6 @@
     metadata:
       name: upgrade-crds-my-vault-secrets-operator
+      annotations:
+        seccomp.security.alpha.kubernetes.io/container: runtime/default
     spec:
       serviceAccountName: my-vault-secrets-operator-upgrade-crds
@@ -27,5 +29,5 @@
       - name: pre-upgrade-crds
         image: hashicorp/vault-secrets-operator:0.8.1
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         env:
         - name: VSO_UPGRADE_CRDS_TIMEOUT
@@ -42,3 +44,9 @@
         securityContext:
           allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
       restartPolicy: Never
```

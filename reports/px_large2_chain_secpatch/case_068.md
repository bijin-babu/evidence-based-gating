# case_068 · CronJob `kyverno-cleanup-update-requests`
*px_large2_chain_secpatch · proposed repair from px_large2_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 changed outside security settings: $.spec.jobTemplate.spec.template.metadata<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container cleanup: securityContext
- container cleanup: resources
- container cleanup: imagePullPolicy
- annotation container.apparmor.security.beta.kubernetes.io/cleanup
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (4):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.jobTemplate.spec.template.spec.automountServiceAccountToken`
- `$.spec.jobTemplate.spec.template.spec.containers[0].command[2]`
- `$.spec.startingDeadlineSeconds`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 11 | 0 |
| kics | 13 | 3 |
| kubescape | 21 | – |

## What changed

| Path | Type |
|---|---|
| `$.spec.jobTemplate.spec.template.metadata` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.jobTemplate.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].securityContext.appArmorProfile` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.jobTemplate.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -20,5 +20,8 @@
       backoffLimit: 3
       template:
-        metadata: null
+        metadata:
+          annotations:
+            container.apparmor.security.beta.kubernetes.io/cleanup: runtime/default
+            seccomp.security.alpha.kubernetes.io/pod: runtime/default
         spec:
           serviceAccountName: kyverno-cleanup-jobs
@@ -26,5 +29,5 @@
           - name: cleanup
             image: bitnami/kubectl:1.28.5
-            imagePullPolicy: null
+            imagePullPolicy: Always
             command:
             - /bin/bash
@@ -37,4 +40,5 @@
             securityContext:
               allowPrivilegeEscalation: false
+              appArmorProfile: runtime/default
               capabilities:
                 drop:
@@ -43,5 +47,17 @@
               readOnlyRootFilesystem: true
               runAsNonRoot: true
+              runAsUser: 10001
               seccompProfile:
                 type: RuntimeDefault
+            resources:
+              limits:
+                cpu: 200m
+                memory: 256Mi
+              requests:
+                cpu: 100m
+                memory: 128Mi
           restartPolicy: OnFailure
+          securityContext:
+            runAsUser: 10001
+            seccompProfile:
+              type: RuntimeDefault
```

# case_126 · CronJob `kyverno-cleanup-ephemeral-reports`
*px_large2_checkov_only_secpatch · proposed repair from px_large2_checkov_only_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_clean; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 changed outside security settings: $.spec.jobTemplate.spec.template.metadata |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container cleanup: resources
- container cleanup: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (2):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.jobTemplate.spec.template.spec.automountServiceAccountToken`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 11 | 0 |

## What changed

| Path | Type |
|---|---|
| `$.spec.jobTemplate.spec.template.metadata` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.jobTemplate.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.jobTemplate.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.jobTemplate.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -20,5 +20,7 @@
       backoffLimit: 3
       template:
-        metadata: null
+        metadata:
+          annotations:
+            seccomp.security.alpha.kubernetes.io/pod: runtime/default
         spec:
           serviceAccountName: kyverno-cleanup-jobs
@@ -26,5 +28,5 @@
           - name: cleanup
             image: bitnami/kubectl:1.28.5
-            imagePullPolicy: null
+            imagePullPolicy: Always
             command:
             - /bin/bash
@@ -45,3 +47,12 @@
               seccompProfile:
                 type: RuntimeDefault
+            resources:
+              requests:
+                cpu: 100m
+                memory: 128Mi
+              limits:
+                cpu: 500m
+                memory: 256Mi
           restartPolicy: OnFailure
+          securityContext:
+            runAsUser: 10001
```

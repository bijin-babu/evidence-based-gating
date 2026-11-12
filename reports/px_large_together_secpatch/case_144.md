# case_144 · Job `my-datahub-system-update`
*px_large_together_secpatch · proposed repair from px_large_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 changed outside security settings: $.spec.template.metadata |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container datahub-system-update-job: securityContext
- container datahub-system-update-job: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (3):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.containers[0].volumeMounts`
- `$.spec.template.spec.volumes`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 12 | 1 |
| kics | 15 | 5 |
| kubescape | 18 | 11 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -18,9 +18,12 @@
       volumes: null
       restartPolicy: Never
-      securityContext: {}
+      securityContext:
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       containers:
       - name: datahub-system-update-job
         image: docker.io/acryldata/datahub-upgrade:v0.14.0.2
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - -u
@@ -106,5 +109,12 @@
         - name: ELASTICSEARCH_INDEX_BUILDER_SETTINGS_REINDEX
           value: 'true'
-        securityContext: {}
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
         volumeMounts: null
         resources:
@@ -115,2 +125,6 @@
             cpu: 300m
             memory: 256Mi
+      automountServiceAccountToken: false
+    metadata:
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
```

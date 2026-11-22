# case_116 · Deployment `my-odoo`
*px_large2_baseline_secpatch · proposed repair from px_large2_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container my-odoo: securityContext
- container my-odoo: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (5):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.strategy.rollingUpdate`
- `$.spec.template.spec.affinity.nodeAffinity`
- `$.spec.template.spec.affinity.podAffinity`
- `$.spec.template.spec.containers[0].envFrom`

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities.add` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.fsGroup` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -43,5 +43,5 @@
         nodeAffinity: null
       securityContext:
-        fsGroup: 0
+        fsGroup: 1001
         fsGroupChangePolicy: Always
         supplementalGroups: []
@@ -50,22 +50,15 @@
       - name: my-odoo
         image: docker.io/bitnami/odoo:17.0.20240905-debian-12-r0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
           allowPrivilegeEscalation: false
           capabilities:
-            add:
-            - CHOWN
-            - FOWNER
-            - SYS_CHROOT
-            - SETGID
-            - SETUID
-            - DAC_OVERRIDE
             drop:
             - ALL
           privileged: false
-          readOnlyRootFilesystem: false
-          runAsGroup: 0
-          runAsNonRoot: false
-          runAsUser: 0
+          readOnlyRootFilesystem: true
+          runAsGroup: 1001
+          runAsNonRoot: true
+          runAsUser: 1001
           seLinuxOptions: {}
           seccompProfile:
```

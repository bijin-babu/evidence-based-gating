# case_032 · Deployment `my-datahub-datahub-frontend`
*px_large_baseline_secpatch · proposed repair from px_large_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container datahub-frontend: securityContext
- container datahub-frontend: resources
- container datahub-frontend: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (3):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.containers[0].volumeMounts`
- `$.spec.template.spec.volumes`

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.cpu` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -18,5 +18,6 @@
   template:
     metadata:
-      annotations: null
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app.kubernetes.io/name: datahub-frontend
@@ -25,12 +26,20 @@
       terminationGracePeriodSeconds: 150
       serviceAccountName: my-datahub-datahub-frontend
-      securityContext: {}
+      securityContext:
+        runAsUser: 1000
       volumes: null
       initContainers: null
       containers:
       - name: datahub-frontend
-        securityContext: {}
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
         image: docker.io/acryldata/datahub-frontend-react:v0.14.0.2
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         lifecycle: {}
         ports:
@@ -105,6 +114,8 @@
         resources:
           limits:
+            cpu: 500m
             memory: 1400Mi
           requests:
             cpu: 100m
             memory: 512Mi
+      automountServiceAccountToken: false
```

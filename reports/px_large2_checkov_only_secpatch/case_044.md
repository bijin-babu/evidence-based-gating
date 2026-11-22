# case_044 · Deployment `my-datahub-datahub-gms`
*px_large2_checkov_only_secpatch · proposed repair from px_large2_checkov_only_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container datahub-gms: securityContext
- container datahub-gms: resources
- container datahub-gms: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (5):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.revisionHistoryLimit`
- `$.spec.template.spec.containers[0].volumeMounts`
- `$.spec.template.spec.initContainers`
- `$.spec.template.spec.volumes`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 14 | 2 |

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
@@ -21,4 +21,6 @@
         app.kubernetes.io/name: datahub-gms
         app.kubernetes.io/instance: my-datahub
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       terminationGracePeriodSeconds: 150
@@ -31,12 +33,20 @@
         ip: 192.168.0.104
       serviceAccountName: my-datahub-datahub-gms
-      securityContext: {}
+      securityContext:
+        runAsUser: 10000
       volumes: null
       initContainers: null
       containers:
       - name: datahub-gms
-        securityContext: {}
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
         image: docker.io/acryldata/datahub-gms:v0.14.0.2
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         ports:
         - name: http
@@ -231,6 +241,8 @@
         resources:
           limits:
+            cpu: 500m
             memory: 2Gi
           requests:
             cpu: 100m
             memory: 1Gi
+      automountServiceAccountToken: false
```

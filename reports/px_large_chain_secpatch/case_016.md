# case_016 · Deployment `my-okteto-reloader`
*px_large_chain_secpatch · proposed repair from px_large_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- container my-okteto-reloader: securityContext
- container my-okteto-reloader: resources
- container my-okteto-reloader: imagePullPolicy
- annotation container.apparmor.security.beta.kubernetes.io/reloader

**Skipped – proposed by the LLM but NOT applied (3):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.networkPolicy`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 13 | 1 |
| kics | 16 | 4 |
| kubescape | 19 | 7 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -34,8 +34,10 @@
         provider: stakater
         version: v1.0.119
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/reloader: runtime/default
     spec:
       containers:
       - image: ghcr.io/stakater/reloader:v1.0.119
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         name: my-okteto-reloader
         env:
@@ -65,7 +67,23 @@
           successThreshold: 1
           initialDelaySeconds: 10
-        securityContext: {}
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 65534
+          seccompProfile:
+            type: RuntimeDefault
         args:
         - --resources-to-ignore=configMaps
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
       securityContext:
         runAsNonRoot: true
```

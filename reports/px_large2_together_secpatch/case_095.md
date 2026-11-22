# case_095 · Deployment `helm-controller`
*px_large2_together_secpatch · proposed repair from px_large2_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container manager: resources
- container manager: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (3):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers[0].args[0]`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 9 | 1 |
| kics | 10 | 4 |
| kubescape | 16 | 9 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.cpu` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.memory` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -38,5 +38,5 @@
               fieldPath: metadata.namespace
         image: ghcr.io/fluxcd/helm-controller:v1.0.1
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         livenessProbe:
           httpGet:
@@ -55,5 +55,7 @@
             port: healthz
         resources:
-          limits: {}
+          limits:
+            cpu: 500m
+            memory: 128Mi
           requests:
             cpu: 100m
@@ -76,2 +78,5 @@
       - emptyDir: {}
         name: temp
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
```

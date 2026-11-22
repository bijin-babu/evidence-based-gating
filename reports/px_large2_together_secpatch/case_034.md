# case_034 · DaemonSet `my-node-feature-discovery-worker`
*px_large2_together_secpatch · proposed repair from px_large2_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container worker: securityContext
- container worker: resources
- container worker: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (3):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.revisionHistoryLimit`
- `$.spec.template.spec.automountServiceAccountToken`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 8 | 1 |
| kics | 13 | 6 |
| kubescape | 16 | 9 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.cpu` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -27,5 +27,9 @@
       dnsPolicy: ClusterFirstWithHostNet
       serviceAccountName: my-node-feature-discovery-worker
-      securityContext: {}
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       containers:
       - name: worker
@@ -37,6 +41,7 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
+          runAsUser: 10000
         image: registry.k8s.io/nfd/node-feature-discovery:v0.16.4
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         livenessProbe:
           grpc:
@@ -63,4 +68,5 @@
         resources:
           limits:
+            cpu: 100m
             memory: 512Mi
           requests:
```

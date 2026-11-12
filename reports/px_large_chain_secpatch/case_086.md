# case_086 · Deployment `my-akhq`
*px_large_chain_secpatch · proposed repair from px_large_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container akhq: securityContext
- container akhq: resources

**Skipped – proposed by the LLM but NOT applied (18):** review these by hand if they are needed

- `$.metadata.labels.app.kubernetes.io/component`
- `$.metadata.namespace`
- `$.spec.template.metadata.labels.app.kubernetes.io/component`
- `$.spec.template.spec.affinity`
- `$.spec.template.spec.containers[0].env`
- `$.spec.template.spec.containers[0].image`
- `$.spec.template.spec.dnsPolicy`
- `$.spec.template.spec.enableServiceLinks`
- `$.spec.template.spec.hostIPC`
- `$.spec.template.spec.hostNetwork`
- `$.spec.template.spec.hostPID`
- `$.spec.template.spec.imagePullSecrets`
- `$.spec.template.spec.nodeSelector`
- `$.spec.template.spec.restartPolicy`
- `$.spec.template.spec.shareProcessNamespace`
- `$.spec.template.spec.terminationGracePeriodSeconds`
- `$.spec.template.spec.tolerations`
- `$.spec.template.spec.topologySpreadConstraints`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 15 | 1 |
| kics | 18 | 4 |
| kubescape | 21 | 7 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -58,7 +58,26 @@
           successThreshold: 1
           failureThreshold: 3
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
       volumes:
       - name: config
         configMap:
           name: my-akhq
+      securityContext:
+        seccompProfile:
+          type: RuntimeDefault
+        sysctls: []
+      automountServiceAccountToken: false
```

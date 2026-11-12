# case_119 · Job `my-vpa-admission-certgen-patch`
*px_large_chain_secpatch · proposed repair from px_large_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container patch: securityContext
- container patch: resources
- container patch: livenessProbe
- container patch: readinessProbe
- annotation container.apparmor.security.beta.kubernetes.io/patch

**Skipped – proposed by the LLM but NOT applied (4):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers[0].args[1]`
- `$.spec.template.spec.containers[0].image`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 16 | 1 |
| kics | 19 | 3 |
| kubescape | 23 | 8 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -25,4 +25,6 @@
         app.kubernetes.io/version: 1.0.0
         app.kubernetes.io/managed-by: Helm
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/patch: runtime/default
     spec:
       restartPolicy: OnFailure
@@ -38,3 +40,37 @@
         - --patch-validating=false
         - --log-level=debug
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 100m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
+        livenessProbe:
+          exec:
+            command:
+            - cat
+            - /tmp/healthy
+          initialDelaySeconds: 5
+          periodSeconds: 5
+        readinessProbe:
+          exec:
+            command:
+            - cat
+            - /tmp/ready
+          initialDelaySeconds: 5
+          periodSeconds: 5
+      securityContext:
+        apparmorProfile: runtime/default
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
+        runAsNonRoot: true
```

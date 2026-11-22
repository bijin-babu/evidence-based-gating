# case_104 · Deployment `primera3par-csp`
*px_large2_together_secpatch · proposed repair from px_large2_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container primera3par-csp: securityContext
- container primera3par-csp: livenessProbe
- container primera3par-csp: readinessProbe
- container primera3par-csp: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (6):** review these by hand if they are needed

- `$.metadata.annotations`
- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers[0].volumeMounts[0].readOnly`
- `$.spec.template.spec.volumes[0].emptyDir`
- `$.spec.template.spec.volumes[0].hostPath`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 16 | 1 |
| kics | 21 | 6 |
| kubescape | 19 | 8 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -28,5 +28,5 @@
             cpu: 100m
             memory: 128Mi
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         env:
         - name: CRD_CLIENT_CONFIG_QPS
@@ -39,6 +39,34 @@
         - name: log-dir
           mountPath: /var/log
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        readinessProbe:
+          httpGet:
+            path: /ready
+            port: 8080
+          initialDelaySeconds: 30
+          periodSeconds: 10
       volumes:
       - name: log-dir
         hostPath:
           path: /var/log
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+        sysctls:
+        - name: kernel.msgmax
+          value: '65536'
```

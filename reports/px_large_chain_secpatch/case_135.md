# case_135 · Deployment `my-gateway`
*px_large_chain_secpatch · proposed repair from px_large_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container istio-proxy: securityContext
- container istio-proxy: livenessProbe
- container istio-proxy: readinessProbe

**Skipped – proposed by the LLM but NOT applied (6):** review these by hand if they are needed

- `$.metadata.annotations.container.apparmor.security.beta.kubernetes.io/my-gateway`
- `$.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod`
- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers[0].image`
- `$.spec.template.spec.networkPolicy`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 9 | 1 |
| kics | 12 | 4 |
| kubescape | 13 | 6 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |
| `$.spec.template.spec.securityContext.sysctls` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -34,20 +34,20 @@
       serviceAccountName: my-gateway
       securityContext:
-        sysctls:
-        - name: net.ipv4.ip_unprivileged_port_start
-          value: '0'
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       containers:
       - name: istio-proxy
         image: auto
         securityContext:
+          allowPrivilegeEscalation: false
           capabilities:
             drop:
             - ALL
-          allowPrivilegeEscalation: false
           privileged: false
           readOnlyRootFilesystem: true
-          runAsUser: 1337
-          runAsGroup: 1337
+          runAsGroup: 10000
           runAsNonRoot: true
+          runAsUser: 10000
         env: null
         ports:
@@ -62,3 +62,15 @@
             cpu: 100m
             memory: 128Mi
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 15090
+          initialDelaySeconds: 15
+          periodSeconds: 20
+        readinessProbe:
+          httpGet:
+            path: /ready
+            port: 15090
+          initialDelaySeconds: 5
+          periodSeconds: 10
       terminationGracePeriodSeconds: 30
```

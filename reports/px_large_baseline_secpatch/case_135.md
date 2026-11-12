# case_135 · Deployment `my-gateway`
*px_large_baseline_secpatch · proposed repair from px_large_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container istio-proxy: securityContext
- container istio-proxy: livenessProbe
- container istio-proxy: readinessProbe

**Skipped – proposed by the LLM but NOT applied (4):** review these by hand if they are needed

- `$.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod`
- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers[0].image`

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -37,17 +37,18 @@
         - name: net.ipv4.ip_unprivileged_port_start
           value: '0'
+        runAsUser: 10000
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
           runAsGroup: 1337
           runAsNonRoot: true
+          runAsUser: 10000
         env: null
         ports:
@@ -62,3 +63,15 @@
             cpu: 100m
             memory: 128Mi
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 15090
+          initialDelaySeconds: 3
+          periodSeconds: 3
+        readinessProbe:
+          httpGet:
+            path: /ready
+            port: 15090
+          initialDelaySeconds: 3
+          periodSeconds: 3
       terminationGracePeriodSeconds: 30
```

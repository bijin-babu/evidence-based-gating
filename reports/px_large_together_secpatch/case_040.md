# case_040 · StatefulSet `my-loki-stack`
*px_large_together_secpatch · proposed repair from px_large_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container loki: securityContext
- container loki: resources
- container loki: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (3):** review these by hand if they are needed

- `$.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod`
- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 11 | 1 |
| kics | 17 | 5 |
| kubescape | 20 | 7 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -37,9 +37,11 @@
         runAsNonRoot: true
         runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
       initContainers: []
       containers:
       - name: loki
         image: grafana/loki:2.6.1
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - -config.file=/etc/loki/loki.yaml
@@ -72,6 +74,16 @@
             port: http-metrics
           initialDelaySeconds: 45
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 1Gi
+          requests:
+            cpu: 200m
+            memory: 512Mi
         securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
           readOnlyRootFilesystem: true
         env: null
```

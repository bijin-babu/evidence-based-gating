# case_040 · StatefulSet `my-loki-stack`
*px_large_baseline_secpatch · proposed repair from px_large_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- container loki: securityContext
- container loki: resources
- container loki: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (4):** review these by hand if they are needed

- `$.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod`
- `$.metadata.namespace`
- `$.spec.template.updateStrategy`
- `$.spec.updateStrategy`

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -41,5 +41,5 @@
       - name: loki
         image: grafana/loki:2.6.1
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - -config.file=/etc/loki/loki.yaml
@@ -72,6 +72,13 @@
             port: http-metrics
           initialDelaySeconds: 45
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 1Gi
         securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
           readOnlyRootFilesystem: true
         env: null
```

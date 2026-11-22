# case_086 · Deployment `my-mimir-distributed-query-scheduler`
*px_large2_chain_secpatch · proposed repair from px_large2_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container query-scheduler: securityContext
- container query-scheduler: resources
- container query-scheduler: livenessProbe
- container query-scheduler: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (1):** review these by hand if they are needed

- `$.metadata.namespace`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 8 | 1 |
| kics | 12 | 5 |
| kubescape | 15 | 7 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seLinuxOptions` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seccompProfile` | security setting |
| `$.spec.template.spec.securityContext.seLinuxOptions` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -42,4 +42,6 @@
         runAsNonRoot: true
         runAsUser: 10001
+        seLinuxOptions:
+          level: s0
         seccompProfile:
           type: RuntimeDefault
@@ -47,5 +49,5 @@
       - name: query-scheduler
         image: grafana/mimir:2.13.0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - -target=query-scheduler
@@ -68,5 +70,9 @@
           containerPort: 9095
           protocol: TCP
-        livenessProbe: null
+        livenessProbe:
+          httpGet:
+            path: /ready
+            port: http-metrics
+          initialDelaySeconds: 45
         readinessProbe:
           httpGet:
@@ -75,4 +81,7 @@
           initialDelaySeconds: 45
         resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
           requests:
             cpu: 100m
@@ -84,4 +93,8 @@
             - ALL
           readOnlyRootFilesystem: true
+          seLinuxOptions:
+            level: s0
+          seccompProfile:
+            type: RuntimeDefault
       topologySpreadConstraints:
       - maxSkew: 1
@@ -108,2 +121,3 @@
       - name: active-queries
         emptyDir: {}
+      automountServiceAccountToken: false
```

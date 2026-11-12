# case_131 · Deployment `my-kubernetes-dashboard-web`
*px_large_checkov_only_secpatch · proposed repair from px_large_checkov_only_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container kubernetes-dashboard-web: securityContext
- container kubernetes-dashboard-web: livenessProbe
- container kubernetes-dashboard-web: readinessProbe
- container kubernetes-dashboard-web: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (2):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 9 | 2 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -35,5 +35,5 @@
       - name: kubernetes-dashboard-web
         image: docker.io/kubernetesui/dashboard-web:1.4.0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - --namespace=default
@@ -64,5 +64,5 @@
           readOnlyRootFilesystem: true
           runAsGroup: 2001
-          runAsUser: 1001
+          runAsUser: 10001
         resources:
           limits:
@@ -72,7 +72,20 @@
             cpu: 100m
             memory: 200Mi
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8000
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8000
+          initialDelaySeconds: 30
+          periodSeconds: 10
       automountServiceAccountToken: true
       securityContext:
         runAsNonRoot: true
+        runAsUser: 10001
         seccompProfile:
           type: RuntimeDefault
```

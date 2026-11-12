# case_056 · Deployment `my-lgtm-distributed-mimir-nginx`
*px_large_chain_secpatch · proposed repair from px_large_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod automountServiceAccountToken = false
- container nginx: resources
- container nginx: livenessProbe
- container nginx: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (3):** review these by hand if they are needed

- `$.metadata.annotations.container.security.prisma.cloud/apparmor-profile`
- `$.metadata.namespace`
- `$.spec.template.metadata.namespace`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 8 | 1 |
| kics | 13 | 4 |
| kubescape | 18 | 7 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -49,5 +49,5 @@
       - name: nginx
         image: docker.io/nginxinc/nginx-unprivileged:1.25-alpine
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         ports:
         - name: http-metric
@@ -76,5 +76,17 @@
         - name: docker-entrypoint-d-override
           mountPath: /docker-entrypoint.d
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
+        livenessProbe:
+          httpGet:
+            path: /
+            port: http-metric
+          initialDelaySeconds: 30
+          periodSeconds: 10
       topologySpreadConstraints:
       - maxSkew: 1
@@ -94,2 +106,3 @@
       - name: docker-entrypoint-d-override
         emptyDir: {}
+      automountServiceAccountToken: false
```

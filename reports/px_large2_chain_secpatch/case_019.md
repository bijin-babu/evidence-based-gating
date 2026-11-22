# case_019 · Deployment `my-lgtm-distributed-mimir-query-frontend`
*px_large2_chain_secpatch · proposed repair from px_large2_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod automountServiceAccountToken = false
- container query-frontend: resources
- container query-frontend: livenessProbe
- container query-frontend: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (4):** review these by hand if they are needed

- `$.metadata.annotations.container.apparmor.security.beta.kubernetes.io/query-frontend`
- `$.metadata.namespace`
- `$.spec.template.metadata.namespace`
- `$.spec.template.spec.containers[0].envFrom`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 8 | 1 |
| kics | 11 | 4 |
| kubescape | 15 | 7 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -48,5 +48,5 @@
       - name: query-frontend
         image: grafana/mimir:2.12.0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - -target=query-frontend
@@ -71,5 +71,10 @@
           containerPort: 9095
           protocol: TCP
-        livenessProbe: null
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: http-metrics
+          initialDelaySeconds: 30
+          periodSeconds: 10
         readinessProbe:
           httpGet:
@@ -78,4 +83,7 @@
           initialDelaySeconds: 45
         resources:
+          limits:
+            cpu: 100m
+            memory: 256Mi
           requests:
             cpu: 20m
@@ -115,2 +123,3 @@
       - name: active-queries
         emptyDir: {}
+      automountServiceAccountToken: false
```

# case_019 · Deployment `my-lgtm-distributed-mimir-query-frontend`
*px_large2_baseline_secpatch · proposed repair from px_large2_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod automountServiceAccountToken = false
- container query-frontend: resources
- container query-frontend: livenessProbe
- container query-frontend: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (2):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.metadata.namespace`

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
@@ -71,5 +71,9 @@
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
@@ -81,4 +85,7 @@
             cpu: 20m
             memory: 128Mi
+          limits:
+            cpu: 500m
+            memory: 512Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -115,2 +122,3 @@
       - name: active-queries
         emptyDir: {}
+      automountServiceAccountToken: false
```

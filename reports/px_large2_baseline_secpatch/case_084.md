# case_084 · StatefulSet `my-lgtm-distributed-mimir-ingester`
*px_large2_baseline_secpatch · proposed repair from px_large2_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod automountServiceAccountToken = false
- container ingester: resources
- container ingester: livenessProbe
- container ingester: imagePullPolicy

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
@@ -80,5 +80,5 @@
       - name: ingester
         image: grafana/mimir:2.12.0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - -target=ingester
@@ -106,5 +106,10 @@
           containerPort: 7946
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
@@ -116,4 +121,7 @@
             cpu: 20m
             memory: 512Mi
+          limits:
+            cpu: 100m
+            memory: 1Gi
         securityContext:
           allowPrivilegeEscalation: false
@@ -126,2 +134,3 @@
           value: '1000'
         envFrom: null
+      automountServiceAccountToken: false
```

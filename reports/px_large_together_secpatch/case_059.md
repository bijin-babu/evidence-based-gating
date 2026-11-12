# case_059 · StatefulSet `my-mimir-distributed-store-gateway-zone-a`
*px_large_together_secpatch · proposed repair from px_large_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod automountServiceAccountToken = false
- container store-gateway: resources
- container store-gateway: livenessProbe
- container store-gateway: imagePullPolicy
- annotation apparmor.security.beta.kubernetes.io/store-gateway

**Skipped – proposed by the LLM but NOT applied (2):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.metadata.namespace`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 8 | 1 |
| kics | 13 | 6 |
| kubescape | 15 | 7 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations.apparmor.security.beta.kubernetes.io/store-gateway` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -56,4 +56,5 @@
       annotations:
         checksum/config: 308b143a911048507e9f00e8a6a3a16d58c4c961d6c487b78ce14bc47acbefb7
+        apparmor.security.beta.kubernetes.io/store-gateway: runtime/default
       namespace: default
     spec:
@@ -91,5 +92,5 @@
       - name: store-gateway
         image: grafana/mimir:2.13.0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - -target=store-gateway
@@ -116,5 +117,10 @@
           containerPort: 7946
           protocol: TCP
-        livenessProbe: null
+        livenessProbe:
+          httpGet:
+            path: /health
+            port: http-metrics
+          initialDelaySeconds: 60
+          periodSeconds: 10
         readinessProbe:
           httpGet:
@@ -123,4 +129,7 @@
           initialDelaySeconds: 60
         resources:
+          limits:
+            cpu: 500m
+            memory: 1Gi
           requests:
             cpu: 100m
@@ -139,2 +148,3 @@
         - name: JAEGER_REPORTER_MAX_QUEUE_SIZE
           value: '1000'
+      automountServiceAccountToken: false
```

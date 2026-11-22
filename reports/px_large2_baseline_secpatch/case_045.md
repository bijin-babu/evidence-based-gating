# case_045 · Deployment `my-external-secrets`
*px_large2_baseline_secpatch · proposed repair from px_large2_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container external-secrets: securityContext
- container external-secrets: resources
- container external-secrets: livenessProbe
- container external-secrets: readinessProbe
- container external-secrets: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (2):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -38,9 +38,9 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10001
           seccompProfile:
             type: RuntimeDefault
         image: ghcr.io/external-secrets/external-secrets:v0.10.3
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - --concurrent=1
@@ -52,3 +52,26 @@
           protocol: TCP
           name: metrics
+        resources:
+          requests:
+            memory: 512Mi
+            cpu: 250m
+          limits:
+            memory: 1Gi
+            cpu: 500m
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        readinessProbe:
+          httpGet:
+            path: /ready
+            port: 8080
+          initialDelaySeconds: 30
+          periodSeconds: 10
       dnsPolicy: ClusterFirst
+      securityContext:
+        runAsUser: 10001
+        runAsNonRoot: true
+        runAsGroup: 3000
```

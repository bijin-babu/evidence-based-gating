# case_148 · Deployment `my-dask-scheduler`
*px_large_baseline_secpatch · proposed repair from px_large_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container my-dask-scheduler: securityContext
- container my-dask-scheduler: resources
- container my-dask-scheduler: livenessProbe
- container my-dask-scheduler: readinessProbe
- container my-dask-scheduler: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (1):** review these by hand if they are needed

- `$.metadata.namespace`

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -28,5 +28,5 @@
       - name: my-dask-scheduler
         image: ghcr.io/dask/dask:2024.1.0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - dask-scheduler
@@ -36,2 +36,33 @@
         - containerPort: 8786
         - containerPort: 8787
+        securityContext:
+          allowPrivilegeEscalation: false
+          readOnlyRootFilesystem: true
+          capabilities:
+            drop:
+            - ALL
+        resources:
+          requests:
+            memory: 256Mi
+            cpu: 500m
+          limits:
+            memory: 512Mi
+            cpu: '1'
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8786
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        readinessProbe:
+          httpGet:
+            path: /ready
+            port: 8786
+          initialDelaySeconds: 30
+          periodSeconds: 10
+      securityContext:
+        runAsUser: 1000
+        runAsNonRoot: true
+        seccompProfile:
+          type: RuntimeDefault
+      automountServiceAccountToken: false
```

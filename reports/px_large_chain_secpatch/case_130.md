# case_130 · Job `secrets-store-csi-driver-keep-crds`
*px_large_chain_secpatch · proposed repair from px_large_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container crds-keep: securityContext
- container crds-keep: resources
- container crds-keep: livenessProbe
- container crds-keep: readinessProbe
- container crds-keep: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (4):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.metadata.labels`
- `$.spec.template.metadata.name`
- `$.spec.template.spec.automountServiceAccountToken`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 1 |
| kics | 20 | 4 |
| kubescape | 24 | 7 |

## What changed

| Path | Type |
|---|---|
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
@@ -33,7 +33,44 @@
         - -p
         - '{"metadata":{"annotations": {"helm.sh/resource-policy": "keep"}}}'
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
+          seLinuxOptions:
+            level: sandbox
+          seccompProfile:
+            type: RuntimeDefault
+        resources:
+          limits:
+            cpu: 200m
+            memory: 256Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 5
+          periodSeconds: 5
+        readinessProbe:
+          httpGet:
+            path: /ready
+            port: 8080
+          initialDelaySeconds: 5
+          periodSeconds: 5
       nodeSelector:
         kubernetes.io/os: linux
       tolerations:
       - operator: Exists
+      securityContext:
+        runAsUser: 10001
+        seLinuxOptions:
+          level: sandbox
+        seccompProfile:
+          type: RuntimeDefault
```

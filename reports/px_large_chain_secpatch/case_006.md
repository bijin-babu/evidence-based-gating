# case_006 · Deployment `my-sentry-snuba-generic-metrics-sets-consumer`
*px_large_chain_secpatch · proposed repair from px_large_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container sentry-snuba: securityContext
- container sentry-snuba: resources
- container sentry-snuba: readinessProbe
- container sentry-snuba: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (24):** review these by hand if they are needed

- `$.metadata.labels.app`
- `$.metadata.labels.app.kubernetes.io/component`
- `$.metadata.labels.app.kubernetes.io/instance`
- `$.metadata.labels.app.kubernetes.io/name`
- `$.metadata.labels.app.kubernetes.io/part-of`
- `$.metadata.labels.app.kubernetes.io/version`
- `$.metadata.labels.chart`
- `$.metadata.labels.heritage`
- `$.metadata.labels.release`
- `$.metadata.namespace`
- `$.spec.selector.matchLabels.app`
- `$.spec.selector.matchLabels.app.kubernetes.io/component`
- `$.spec.selector.matchLabels.app.kubernetes.io/instance`
- `$.spec.selector.matchLabels.app.kubernetes.io/name`
- `$.spec.selector.matchLabels.release`
- `$.spec.selector.matchLabels.role`
- `$.spec.template.metadata.labels.app`
- `$.spec.template.metadata.labels.app.kubernetes.io/component`
- `$.spec.template.metadata.labels.app.kubernetes.io/instance`
- `$.spec.template.metadata.labels.app.kubernetes.io/name`
- `$.spec.template.metadata.labels.release`
- `$.spec.template.metadata.labels.role`
- `$.spec.template.spec.containers[0].envFrom`
- `$.spec.template.spec.volumes.length`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 1 |
| kics | 21 | 4 |
| kubescape | 23 | 6 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -36,5 +36,5 @@
       - name: sentry-snuba
         image: getsentry/snuba:24.7.1
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         command:
         - snuba
@@ -73,7 +73,38 @@
           name: config
           readOnly: true
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 200m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+          seccompProfile:
+            type: RuntimeDefault
+        readinessProbe:
+          exec:
+            command:
+            - cat
+            - /tmp/health.txt
+          initialDelaySeconds: 5
+          periodSeconds: 30
       volumes:
       - name: config
         configMap:
           name: my-sentry-snuba
+      securityContext:
+        fsGroup: 1001
+        runAsGroup: 1001
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+      automountServiceAccountToken: false
```

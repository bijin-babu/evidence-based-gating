# case_089 · StatefulSet `my-sentry-sentry-redis-master`
*px_large_chain_secpatch · proposed repair from px_large_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container redis: securityContext
- container redis: resources
- container redis: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (23):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.affinity.nodeAffinity`
- `$.spec.template.spec.containers[0].env.length`
- `$.spec.template.spec.containers[0].env[2].value`
- `$.spec.template.spec.containers[0].volumeMounts.length`
- `$.spec.template.spec.containers[0].volumeMounts[0].mountPath`
- `$.spec.template.spec.containers[0].volumeMounts[0].name`
- `$.spec.template.spec.containers[0].volumeMounts[0].subPath`
- `$.spec.template.spec.containers[0].volumeMounts[1].mountPath`
- `$.spec.template.spec.containers[0].volumeMounts[1].name`
- `$.spec.template.spec.containers[0].volumeMounts[2].mountPath`
- `$.spec.template.spec.containers[0].volumeMounts[2].name`
- `$.spec.template.spec.containers[0].volumeMounts[3].mountPath`
- `$.spec.template.spec.containers[0].volumeMounts[3].name`
- `$.spec.template.spec.containers[0].volumeMounts[4].mountPath`
- `$.spec.template.spec.containers[0].volumeMounts[4].name`
- `$.spec.template.spec.containers[0].volumeMounts[5].mountPath`
- `$.spec.template.spec.containers[0].volumeMounts[5].name`
- `$.spec.template.spec.volumes.length`
- `$.spec.template.spec.volumes[3].emptyDir`
- `$.spec.template.spec.volumes[3].name`
- `$.spec.template.spec.volumes[3].secret`
- `$.spec.template.spec.volumes[4].name`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 15 | 1 |
| kics | 21 | 7 |
| kubescape | 24 | 10 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.cpu` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.memory` | security setting |
| `$.spec.template.spec.containers[0].resources.requests.cpu` | security setting |
| `$.spec.template.spec.containers[0].resources.requests.memory` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seLinuxOptions` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -38,4 +38,10 @@
       securityContext:
         fsGroup: 1001
+        runAsNonRoot: true
+        runAsUser: 10000
+        seLinuxOptions:
+          level: s0
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccountName: my-sentry-sentry-redis
       affinity:
@@ -56,7 +62,12 @@
       - name: redis
         image: docker.io/bitnami/redis:7.0.11-debian-11-r12
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
-          runAsUser: 1001
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsUser: 10000
         command:
         - /bin/bash
@@ -101,6 +112,10 @@
             - /health/ping_readiness_local.sh 1
         resources:
-          limits: {}
-          requests: {}
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
         volumeMounts:
         - name: start-scripts
@@ -132,4 +147,5 @@
       - name: tmp
         emptyDir: {}
+      automountServiceAccountToken: false
   volumeClaimTemplates:
   - metadata:
```

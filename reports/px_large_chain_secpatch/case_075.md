# case_075 · StatefulSet `my-grafana-loki-memcachedfrontend`
*px_large_chain_secpatch · proposed repair from px_large_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container memcached: securityContext
- container memcached: resources
- container memcached: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (4):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.updateStrategy`
- `$.spec.updateStrategy`
- `$.spec.volumeClaimTemplates`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 5 | 1 |
| kics | 9 | 6 |
| kubescape | 7 | 6 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.ephemeral-storage` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.ephemeralStorage` | security setting |
| `$.spec.template.spec.containers[0].resources.requests.ephemeral-storage` | security setting |
| `$.spec.template.spec.containers[0].resources.requests.ephemeralStorage` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seLinuxOptions.level` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -47,4 +47,7 @@
         fsGroup: 1001
         fsGroupChangePolicy: Always
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
         supplementalGroups: []
         sysctls: []
@@ -54,5 +57,5 @@
       - name: memcached
         image: docker.io/bitnami/memcached:1.6.29-debian-12-r6
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
           allowPrivilegeEscalation: false
@@ -64,6 +67,7 @@
           runAsGroup: 1001
           runAsNonRoot: true
-          runAsUser: 1001
-          seLinuxOptions: {}
+          runAsUser: 10001
+          seLinuxOptions:
+            level: sandbox
           seccompProfile:
             type: RuntimeDefault
@@ -97,9 +101,9 @@
           limits:
             cpu: 150m
-            ephemeral-storage: 2Gi
+            ephemeralStorage: 2Gi
             memory: 192Mi
           requests:
             cpu: 100m
-            ephemeral-storage: 50Mi
+            ephemeralStorage: 50Mi
             memory: 128Mi
         volumeMounts:
```

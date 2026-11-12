# case_075 · StatefulSet `my-grafana-loki-memcachedfrontend`
*px_large_baseline_secpatch · proposed repair from px_large_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container memcached: securityContext
- container memcached: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (1):** review these by hand if they are needed

- `$.metadata.namespace`

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.fsGroup` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -45,5 +45,5 @@
         nodeAffinity: null
       securityContext:
-        fsGroup: 1001
+        fsGroup: 10000
         fsGroupChangePolicy: Always
         supplementalGroups: []
@@ -54,5 +54,5 @@
       - name: memcached
         image: docker.io/bitnami/memcached:1.6.29-debian-12-r6
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
           allowPrivilegeEscalation: false
@@ -62,7 +62,7 @@
           privileged: false
           readOnlyRootFilesystem: true
-          runAsGroup: 1001
+          runAsGroup: 10000
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10000
           seLinuxOptions: {}
           seccompProfile:
```

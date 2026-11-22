# case_047 · Job `my-consul-consul-gateway-resources`
*px_large2_baseline_secpatch · proposed repair from px_large2_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container gateway-resources: securityContext
- container gateway-resources: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (3):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.metadata.name`
- `$.spec.template.spec.automountServiceAccountToken`

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities.add` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -34,14 +34,12 @@
         securityContext:
           allowPrivilegeEscalation: false
-          readOnlyRootFilesystem: true
           capabilities:
             drop:
             - ALL
-            add:
-            - NET_BIND_SERVICE
+          readOnlyRootFilesystem: true
           runAsNonRoot: true
+          runAsUser: 10001
           seccompProfile:
             type: RuntimeDefault
-          runAsUser: 100
         command:
         - consul-k8s-control-plane
@@ -72,6 +70,12 @@
           mountPath: /consul/config
           readOnly: true
+        imagePullPolicy: Always
       volumes:
       - name: config
         configMap:
           name: my-consul-consul-gateway-resources-config
+      securityContext:
+        runAsUser: 10001
+        runAsNonRoot: true
+        runAsGroup: 3000
+        fsGroup: 2000
```

# case_028 · Deployment `my-okteto-okteto-nginx-controller`
*px_large2_together_secpatch · proposed repair from px_large2_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container controller: securityContext
- container controller: resources

**Skipped – proposed by the LLM but NOT applied (2):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 11 | 1 |
| kics | 14 | 5 |
| kubescape | 20 | 8 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities.add` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -52,17 +52,13 @@
         - --default-backend-service=$(POD_NAMESPACE)/$(OKTETO_NAME)-ingress-nginx-defaultbackend
         securityContext:
-          runAsNonRoot: true
-          runAsUser: 101
-          allowPrivilegeEscalation: true
-          seccompProfile:
-            type: RuntimeDefault
+          allowPrivilegeEscalation: false
           capabilities:
             drop:
             - ALL
-            add:
-            - NET_BIND_SERVICE
-            - SYS_ADMIN
-            - SYS_CHROOT
-          readOnlyRootFilesystem: false
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
+          seccompProfile:
+            type: RuntimeDefault
         env:
         - name: POD_NAME
@@ -109,4 +105,7 @@
           protocol: TCP
         resources:
+          limits:
+            cpu: 500m
+            memory: 200Mi
           requests:
             cpu: 100m
@@ -139,2 +138,6 @@
       serviceAccountName: my-okteto-okteto-nginx
       terminationGracePeriodSeconds: 300
+      securityContext:
+        fsGroup: 2000
+        runAsNonRoot: true
+        runAsUser: 10001
```

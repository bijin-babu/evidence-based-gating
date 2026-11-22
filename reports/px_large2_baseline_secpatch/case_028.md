# case_028 · Deployment `my-okteto-okteto-nginx-controller`
*px_large2_baseline_secpatch · proposed repair from px_large2_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container controller: securityContext
- container controller: resources

**Skipped – proposed by the LLM but NOT applied (2):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities.add.length` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities.add[1]` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities.drop.length` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -52,17 +52,17 @@
         - --default-backend-service=$(POD_NAMESPACE)/$(OKTETO_NAME)-ingress-nginx-defaultbackend
         securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            add:
+            - NET_BIND_SERVICE
+            - SYS_CHROOT
+            drop:
+            - ALL
+            - SYS_ADMIN
+          readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 101
-          allowPrivilegeEscalation: true
+          runAsUser: 10001
           seccompProfile:
             type: RuntimeDefault
-          capabilities:
-            drop:
-            - ALL
-            add:
-            - NET_BIND_SERVICE
-            - SYS_ADMIN
-            - SYS_CHROOT
-          readOnlyRootFilesystem: false
         env:
         - name: POD_NAME
@@ -112,4 +112,7 @@
             cpu: 100m
             memory: 90Mi
+          limits:
+            cpu: 500m
+            memory: 200Mi
       nodeSelector:
         kubernetes.io/os: linux
@@ -139,2 +142,5 @@
       serviceAccountName: my-okteto-okteto-nginx
       terminationGracePeriodSeconds: 300
+      securityContext:
+        runAsUser: 10001
+        runAsNonRoot: true
```

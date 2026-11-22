# case_125 · Job `my-vela-core-cluster-gateway-tls-secret-create`
*px_large2_checkov_only_secpatch · proposed repair from px_large2_checkov_only_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container create: securityContext
- container create: resources
- container create: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (2):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 16 | 1 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -29,5 +29,5 @@
       - name: create
         image: oamdev/kube-webhook-certgen:v2.4.1
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - create
@@ -37,4 +37,17 @@
         - --cert-name=tls.crt
         - --key-name=tls.key
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+        resources:
+          limits:
+            cpu: 500m
+            memory: 256Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
       restartPolicy: OnFailure
       serviceAccountName: my-vela-core-cluster-gateway-admission
@@ -42,3 +55,5 @@
         runAsGroup: 2000
         runAsNonRoot: true
-        runAsUser: 2000
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
```

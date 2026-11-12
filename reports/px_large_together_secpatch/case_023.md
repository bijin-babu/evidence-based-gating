# case_023 · Deployment `my-plane-ce-api-wl`
*px_large_together_secpatch · proposed repair from px_large_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container my-plane-ce-api: securityContext
- container my-plane-ce-api: livenessProbe
- container my-plane-ce-api: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (8):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.metadata.namespace`
- `$.spec.template.spec.containers[0].envFrom.length`
- `$.spec.template.spec.containers[0].envFrom[1].configMapRef`
- `$.spec.template.spec.containers[0].envFrom[1].secretRef`
- `$.spec.template.spec.containers[0].volumeMounts`
- `$.spec.template.spec.serviceAccountName`
- `$.spec.template.spec.volumes`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 16 | 1 |
| kics | 18 | 4 |
| kubescape | 18 | 9 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -16,8 +16,9 @@
       annotations:
         timestamp: 2024-09-16 17:41:30.383637693 +0930 ACST m=+1.340254066
+        seccomp.security.alpha.kubernetes.io/pod: docker/default
     spec:
       containers:
       - name: my-plane-ce-api
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         image: makeplane/plane-backend:stable
         stdin: true
@@ -54,4 +55,27 @@
           successThreshold: 1
           timeoutSeconds: 1
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+        livenessProbe:
+          httpGet:
+            path: /
+            port: 8000
+            scheme: HTTP
+          initialDelaySeconds: 10
+          periodSeconds: 10
+          successThreshold: 1
+          timeoutSeconds: 1
       serviceAccount: my-plane-ce-srv-account
       serviceAccountName: my-plane-ce-srv-account
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 1000
+        seccompProfile:
+          type: RuntimeDefault
+      automountServiceAccountToken: false
```

# case_138 · Deployment `my-plane-ce-admin-wl`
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
- container my-plane-ce-admin: securityContext
- container my-plane-ce-admin: livenessProbe
- container my-plane-ce-admin: readinessProbe
- container my-plane-ce-admin: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (13):** review these by hand if they are needed

- `$.metadata.labels`
- `$.metadata.namespace`
- `$.spec.selector.matchLabels.app.kubernetes.io/name`
- `$.spec.selector.matchLabels.app.name`
- `$.spec.template.metadata.labels.app.kubernetes.io/component`
- `$.spec.template.metadata.labels.app.kubernetes.io/instance`
- `$.spec.template.metadata.labels.app.kubernetes.io/managed-by`
- `$.spec.template.metadata.labels.app.kubernetes.io/name`
- `$.spec.template.metadata.labels.app.kubernetes.io/part-of`
- `$.spec.template.metadata.labels.app.kubernetes.io/version`
- `$.spec.template.metadata.labels.app.name`
- `$.spec.template.metadata.namespace`
- `$.spec.template.spec.serviceAccount`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 16 | 1 |
| kics | 18 | 4 |
| kubescape | 18 | 8 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -16,8 +16,9 @@
       annotations:
         timestamp: 2024-09-16 17:41:30.383650233 +0930 ACST m=+1.340266606
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       containers:
       - name: my-plane-ce-admin
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         image: makeplane/plane-admin:stable
         stdin: true
@@ -35,4 +36,31 @@
         - admin/server.js
         - admin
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
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 3
+          periodSeconds: 3
+        readinessProbe:
+          httpGet:
+            path: /ready
+            port: 8080
+          initialDelaySeconds: 3
+          periodSeconds: 3
       serviceAccount: my-plane-ce-srv-account
       serviceAccountName: my-plane-ce-srv-account
+      securityContext:
+        fsGroup: 2000
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+      automountServiceAccountToken: false
```

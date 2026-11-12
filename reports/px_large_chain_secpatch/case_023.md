# case_023 · Deployment `my-plane-ce-api-wl`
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
- container my-plane-ce-api: securityContext
- container my-plane-ce-api: livenessProbe
- container my-plane-ce-api: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (19):** review these by hand if they are needed

- `$.metadata.labels`
- `$.metadata.namespace`
- `$.spec.selector.matchLabels.app.kubernetes.io/name`
- `$.spec.selector.matchLabels.app.name`
- `$.spec.template.metadata.annotations.timestamp`
- `$.spec.template.metadata.labels.app.kubernetes.io/component`
- `$.spec.template.metadata.labels.app.kubernetes.io/name`
- `$.spec.template.metadata.labels.app.kubernetes.io/part-of`
- `$.spec.template.metadata.labels.app.kubernetes.io/version`
- `$.spec.template.metadata.labels.app.name`
- `$.spec.template.metadata.namespace`
- `$.spec.template.spec.containers[0].envFrom.length`
- `$.spec.template.spec.containers[0].envFrom[1].configMapRef`
- `$.spec.template.spec.containers[0].envFrom[1].secretRef`
- `$.spec.template.spec.containers[0].stdin`
- `$.spec.template.spec.containers[0].tty`
- `$.spec.template.spec.containers[0].volumeMounts`
- `$.spec.template.spec.serviceAccount`
- `$.spec.template.spec.volumes`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 16 | 1 |
| kics | 18 | 5 |
| kubescape | 18 | 8 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -19,5 +19,5 @@
       containers:
       - name: my-plane-ce-api
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         image: makeplane/plane-backend:stable
         stdin: true
@@ -54,4 +54,32 @@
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
+          failureThreshold: 3
+          httpGet:
+            path: /
+            port: 8000
+            scheme: HTTP
+          periodSeconds: 10
+          successThreshold: 1
+          timeoutSeconds: 1
       serviceAccount: my-plane-ce-srv-account
       serviceAccountName: my-plane-ce-srv-account
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seLinuxOptions:
+          level: s0
+        seccompProfile:
+          type: RuntimeDefault
+        sysctls:
+        - name: kernel.msgmax
+          value: '65536'
+      automountServiceAccountToken: false
```

# case_073 · Deployment `my-redpanda-console`
*px_large2_chain_secpatch · proposed repair from px_large2_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container console: securityContext
- container console: resources
- container console: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (10):** review these by hand if they are needed

- `$.metadata.annotations.container.apparmor.security.beta.kubernetes.io/console`
- `$.metadata.creationTimestamp`
- `$.metadata.namespace`
- `$.spec.template.metadata.creationTimestamp`
- `$.spec.template.metadata.labels.app.kubernetes.io/component`
- `$.spec.template.metadata.labels.app.kubernetes.io/part-of`
- `$.spec.template.metadata.labels.app.kubernetes.io/version`
- `$.spec.template.spec.volumes[1].secret.defaultMode`
- `$.spec.template.spec.volumes[2].secret.defaultMode`
- `$.spec.template.spec.volumes[3].secret.defaultMode`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 13 | 1 |
| kics | 18 | 4 |
| kubescape | 22 | 8 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seLinuxOptions` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seLinuxOptions` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -30,5 +30,5 @@
     spec:
       affinity: {}
-      automountServiceAccountToken: true
+      automountServiceAccountToken: false
       containers:
       - args:
@@ -42,5 +42,5 @@
         envFrom: []
         image: docker.redpanda.com/redpandadata/console:v2.7.0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         livenessProbe:
           failureThreshold: 3
@@ -66,7 +66,21 @@
           successThreshold: 1
           timeoutSeconds: 1
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
         securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
           runAsNonRoot: true
+          runAsUser: 10001
+          seLinuxOptions:
+            level: s0
         volumeMounts:
         - mountPath: /etc/console/configs
@@ -88,5 +102,9 @@
       securityContext:
         fsGroup: 99
-        runAsUser: 99
+        runAsUser: 10001
+        seLinuxOptions:
+          level: s0
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccountName: my-redpanda-console
       tolerations: []
```

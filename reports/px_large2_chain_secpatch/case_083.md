# case_083 · Deployment `my-headlamp`
*px_large2_chain_secpatch · proposed repair from px_large2_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container headlamp: securityContext
- container headlamp: resources
- container headlamp: imagePullPolicy
- annotation container.apparmor.security.beta.kubernetes.io/headlamp
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (3):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers[0].env`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 13 | 1 |
| kics | 17 | 3 |
| kubescape | 21 | 7 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -20,16 +20,27 @@
         app.kubernetes.io/name: headlamp
         app.kubernetes.io/instance: my-headlamp
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/headlamp: runtime/default
+        seccomp.security.alpha.kubernetes.io/pod: docker/default
     spec:
       serviceAccountName: my-headlamp
-      securityContext: {}
+      securityContext:
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       containers:
       - name: headlamp
         securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
           privileged: false
+          readOnlyRootFilesystem: true
           runAsGroup: 101
           runAsNonRoot: true
-          runAsUser: 100
+          runAsUser: 10000
         image: ghcr.io/headlamp-k8s/headlamp:v0.25.1
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         env: null
         args:
@@ -48,3 +59,9 @@
             path: /
             port: http
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
```

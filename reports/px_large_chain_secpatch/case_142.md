# case_142 · Deployment `my-apm-server-apm-server`
*px_large_chain_secpatch · proposed repair from px_large_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container apm-server: securityContext
- container apm-server: imagePullPolicy
- annotation container.apparmor.security.beta.kubernetes.io/apm-server
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (17):** review these by hand if they are needed

- `$.metadata.annotations`
- `$.metadata.labels.app.kubernetes.io/instance`
- `$.metadata.labels.app.kubernetes.io/name`
- `$.metadata.namespace`
- `$.spec.+   networkPolicy`
- `$.spec.template.metadata.annotations.container.security.kubernetes.io/apm-server`
- `$.spec.template.metadata.labels.app.kubernetes.io/instance`
- `$.spec.template.metadata.labels.app.kubernetes.io/name`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers[0].env[0].name`
- `$.spec.template.spec.containers[0].env[0].value`
- `$.spec.template.spec.containers[0].env[0].valueFrom`
- `$.spec.template.spec.containers[0].env[1].name`
- `$.spec.template.spec.containers[0].env[1].value`
- `$.spec.template.spec.containers[0].env[1].valueFrom`
- `$.spec.template.spec.containers[0].volumeMounts.length`
- `$.spec.template.spec.volumes.length`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 12 | 1 |
| kics | 14 | 3 |
| kubescape | 16 | 6 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations.container.apparmor.security.beta.kubernetes.io/apm-server` | security setting |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.apparmorProfile` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seccompProfile` | security setting |
| `$.spec.template.spec.securityContext.apparmorProfile` | security setting |
| `$.spec.template.spec.securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -21,9 +21,14 @@
       annotations:
         configChecksum: 419ef482d483060174d1c7b33552376f631ec6d695eaa23665d8a7cc7b4fb56
+        container.apparmor.security.beta.kubernetes.io/apm-server: runtime/default
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       securityContext:
+        apparmorProfile: runtime/default
         fsGroup: 1000
-        runAsGroup: 0
-        runAsUser: 1000
+        runAsGroup: 1000
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccountName: my-apm-server-apm-server
       volumes:
@@ -35,5 +40,5 @@
       - name: apm-server
         image: docker.elastic.co/apm/apm-server:8.5.1
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         env:
         - name: ELASTICSEARCH_USERNAME
@@ -48,8 +53,16 @@
               name: elasticsearch-master-credentials
         securityContext:
+          allowPrivilegeEscalation: false
+          apparmorProfile: runtime/default
+          capabilities:
+            drop:
+            - ALL
           privileged: false
-          runAsGroup: 0
+          readOnlyRootFilesystem: true
+          runAsGroup: 1000
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
+          seccompProfile:
+            type: RuntimeDefault
         livenessProbe:
           failureThreshold: 3
```

# case_072 · Deployment `my-vertical-pod-autoscaler-admission-controller`
*px_large_together_secpatch · proposed repair from px_large_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- container admission-controller: securityContext
- container admission-controller: resources
- container admission-controller: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (2):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 12 | 1 |
| kics | 17 | 6 |
| kubescape | 20 | 9 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -25,4 +25,5 @@
       annotations:
         checksum/tls-secret: ca9725211c8441f3586abcb415d562db4bcd9425d08d73e47dde8c0b05eaeb46
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       serviceAccountName: my-vertical-pod-autoscaler-admission-controller
@@ -33,7 +34,15 @@
       containers:
       - name: admission-controller
-        securityContext: {}
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsGroup: 65534
+          runAsNonRoot: true
+          runAsUser: 65534
         image: registry.k8s.io/autoscaling/vpa-admission-controller:1.2.1
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - --address=:8944
@@ -71,5 +80,11 @@
           failureThreshold: 3
           successThreshold: 1
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
         volumeMounts:
         - name: tls-secret
```

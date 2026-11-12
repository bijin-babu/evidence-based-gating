# case_118 · Deployment `chaos-controller-manager`
*px_large_chain_secpatch · proposed repair from px_large_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container chaos-mesh: securityContext
- container chaos-mesh: resources
- container chaos-mesh: livenessProbe
- container chaos-mesh: readinessProbe
- container chaos-mesh: imagePullPolicy
- annotation container.apparmor.security.beta.kubernetes.io/chaos-mesh
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (3):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.affinity`
- `$.spec.template.spec.automountServiceAccountToken`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 17 | 1 |
| kics | 22 | 4 |
| kubescape | 21 | 8 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations.container.apparmor.security.beta.kubernetes.io/chaos-mesh` | security setting |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.cpu` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.memory` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -31,13 +31,21 @@
       annotations:
         rollme: Kwj9I
+        container.apparmor.security.beta.kubernetes.io/chaos-mesh: runtime/default
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
-      securityContext: {}
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccountName: chaos-controller-manager
       containers:
       - name: chaos-mesh
         image: ghcr.io/chaos-mesh/chaos-mesh:v2.6.4
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         resources:
-          limits: {}
+          limits:
+            cpu: 50m
+            memory: 512Mi
           requests:
             cpu: 25m
@@ -137,4 +145,24 @@
         - name: ctrl
           containerPort: 10082
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 10080
+          initialDelaySeconds: 3
+          periodSeconds: 10
+        readinessProbe:
+          httpGet:
+            path: /ready
+            port: 10080
+          initialDelaySeconds: 3
+          periodSeconds: 10
       volumes:
       - name: webhook-certs
```

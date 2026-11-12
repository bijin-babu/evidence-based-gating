# case_118 · Deployment `chaos-controller-manager`
*px_large_together_secpatch · proposed repair from px_large_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container chaos-mesh: securityContext
- container chaos-mesh: resources
- container chaos-mesh: livenessProbe
- container chaos-mesh: readinessProbe
- container chaos-mesh: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (5):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.metadata.annotations.pod.alpha.kubernetes.io/init-containers`
- `$.spec.template.spec.affinity`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.volumes.length`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 17 | 1 |
| kics | 22 | 6 |
| kubescape | 21 | 10 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.cpu` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.memory` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -31,13 +31,18 @@
       annotations:
         rollme: Kwj9I
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
-      securityContext: {}
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
       serviceAccountName: chaos-controller-manager
       containers:
       - name: chaos-mesh
         image: ghcr.io/chaos-mesh/chaos-mesh:v2.6.4
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         resources:
-          limits: {}
+          limits:
+            cpu: 500m
+            memory: 512Mi
           requests:
             cpu: 25m
@@ -137,4 +142,24 @@
         - name: ctrl
           containerPort: 10082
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

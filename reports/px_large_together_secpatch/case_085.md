# case_085 · Deployment `my-victoria-metrics-agent`
*px_large_together_secpatch · proposed repair from px_large_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container vmagent: securityContext
- container vmagent: resources
- container vmagent: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (3):** review these by hand if they are needed

- `$.metadata.annotations`
- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 16 | 1 |
| kics | 19 | 4 |
| kubescape | 22 | 8 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seLinuxOptions` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -25,10 +25,23 @@
     spec:
       serviceAccountName: my-victoria-metrics-agent
-      securityContext: {}
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10001
+        seLinuxOptions:
+          level: sandbox
+        seccompProfile:
+          type: RuntimeDefault
       containers:
       - name: vmagent
-        securityContext: {}
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
         image: victoriametrics/vmagent:v1.103.0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         workingDir: /
         args:
@@ -59,4 +72,11 @@
         - name: config
           mountPath: /config
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 100m
+            memory: 256Mi
       volumes:
       - name: tmpdata
```

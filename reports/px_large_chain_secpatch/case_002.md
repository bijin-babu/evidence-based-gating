# case_002 · DaemonSet `my-kured`
*px_large_chain_secpatch · proposed repair from px_large_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod hostPID = false
- container kured: securityContext
- container kured: resources
- container kured: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (4):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.volumes[0].hostPath.path`
- `$.spec.template.spec.volumes[0].hostPath.type`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 16 | 1 |
| kics | 22 | 6 |
| kubescape | 24 | 9 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.privileged` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.hostPID` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -29,14 +29,26 @@
       serviceAccountName: my-kured
       hostNetwork: false
-      hostPID: true
+      hostPID: false
       restartPolicy: Always
       containers:
       - name: kured
         image: ghcr.io/kubereboot/kured:1.16.0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
-          privileged: true
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          privileged: false
           readOnlyRootFilesystem: true
-        resources: {}
+          runAsNonRoot: true
+          runAsUser: 10001
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 200m
+            memory: 256Mi
         command:
         - /usr/bin/kured
@@ -93,2 +105,9 @@
           path: /var/run
           type: Directory
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10001
+        seLinuxOptions:
+          level: sandbox
+        seccompProfile:
+          type: RuntimeDefault
```

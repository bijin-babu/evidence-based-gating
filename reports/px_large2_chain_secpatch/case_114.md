# case_114 · Deployment `my-grafana-operator`
*px_large2_chain_secpatch · proposed repair from px_large2_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container grafana-operator: securityContext
- container grafana-operator: imagePullPolicy
- annotation container.apparmor.security.beta.kubernetes.io/grafana-operator

**Skipped – proposed by the LLM but NOT applied (5):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.strategy.rollingUpdate`
- `$.spec.strategy.type`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers[0].args[0]`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 6 | 1 |
| kics | 9 | 3 |
| kubescape | 10 | 6 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seLinuxOptions.level` | security setting |
| `$.spec.template.spec.securityContext.fsGroup` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -28,4 +28,6 @@
         helm.sh/chart: grafana-operator-4.6.3
         app.kubernetes.io/component: operator
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/grafana-operator: runtime/default
     spec:
       automountServiceAccountToken: true
@@ -42,5 +44,5 @@
       serviceAccountName: my-grafana-operator
       securityContext:
-        fsGroup: 1001
+        fsGroup: 10001
         fsGroupChangePolicy: Always
         supplementalGroups: []
@@ -49,5 +51,5 @@
       - name: grafana-operator
         image: docker.io/bitnami/grafana-operator:5.13.0-debian-12-r0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
           allowPrivilegeEscalation: false
@@ -57,8 +59,9 @@
           privileged: false
           readOnlyRootFilesystem: true
-          runAsGroup: 1001
+          runAsGroup: 10001
           runAsNonRoot: true
-          runAsUser: 1001
-          seLinuxOptions: {}
+          runAsUser: 10001
+          seLinuxOptions:
+            level: sandbox
           seccompProfile:
             type: RuntimeDefault
```

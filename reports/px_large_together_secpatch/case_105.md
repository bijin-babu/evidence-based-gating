# case_105 · DaemonSet `my-grafana-loki-promtail`
*px_large_together_secpatch · proposed repair from px_large_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container promtail: securityContext
- container promtail: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (8):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers[0].volumeMounts[1].readOnly`
- `$.spec.template.spec.containers[0].volumeMounts[4].readOnly`
- `$.spec.template.spec.volumes[2].hostPath.type`
- `$.spec.template.spec.volumes[3].hostPath.type`
- `$.spec.template.spec.volumes[4].hostPath.type`
- `$.spec.updateStrategy.rollingUpdate`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 7 | 1 |
| kics | 12 | 6 |
| kubescape | 13 | 7 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.fsGroup` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -51,5 +51,5 @@
         nodeAffinity: null
       securityContext:
-        fsGroup: 0
+        fsGroup: 65534
         fsGroupChangePolicy: Always
         supplementalGroups: []
@@ -60,5 +60,5 @@
       - name: promtail
         image: docker.io/bitnami/promtail:3.1.1-debian-12-r3
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
           allowPrivilegeEscalation: false
@@ -68,7 +68,7 @@
           privileged: false
           readOnlyRootFilesystem: true
-          runAsGroup: 0
-          runAsNonRoot: false
-          runAsUser: 0
+          runAsGroup: 65534
+          runAsNonRoot: true
+          runAsUser: 65534
           seLinuxOptions: {}
           seccompProfile:
```

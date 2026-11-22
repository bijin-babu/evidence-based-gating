# case_048 · StatefulSet `my-dragonfly-redis-replicas`
*px_large2_checkov_only_secpatch · proposed repair from px_large2_checkov_only_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (37):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.containers[0].env.length`
- `$.spec.template.spec.containers[0].env[5].name`
- `$.spec.template.spec.containers[0].env[5].value`
- `$.spec.template.spec.containers[0].env[5].valueFrom`
- `$.spec.template.spec.containers[0].env[6].name`
- `$.spec.template.spec.containers[0].env[6].value`
- `$.spec.template.spec.containers[0].env[6].valueFrom`
- `$.spec.template.spec.containers[0].image`
- `$.spec.template.spec.containers[0].imagePullPolicy`
- `$.spec.template.spec.containers[0].livenessProbe.exec.command.length`
- `$.spec.template.spec.containers[0].livenessProbe.exec.command[0]`
- `$.spec.template.spec.containers[0].livenessProbe.exec.command[1]`
- `$.spec.template.spec.containers[0].livenessProbe.failureThreshold`
- `$.spec.template.spec.containers[0].livenessProbe.successThreshold`
- `$.spec.template.spec.containers[0].livenessProbe.timeoutSeconds`
- `$.spec.template.spec.containers[0].name`
- `$.spec.template.spec.containers[0].ports`
- `$.spec.template.spec.containers[0].readinessProbe.exec.command.length`
- `$.spec.template.spec.containers[0].readinessProbe.exec.command[0]`
- `$.spec.template.spec.containers[0].readinessProbe.exec.command[1]`
- `$.spec.template.spec.containers[0].readinessProbe.failureThreshold`
- `$.spec.template.spec.containers[0].readinessProbe.successThreshold`
- `$.spec.template.spec.containers[0].readinessProbe.timeoutSeconds`
- `$.spec.template.spec.containers[0].resources.limits.cpu`
- `$.spec.template.spec.containers[0].resources.limits.ephemeral-storage`
- `$.spec.template.spec.containers[0].resources.limits.memory`
- `$.spec.template.spec.containers[0].resources.requests.ephemeral-storage`
- `$.spec.template.spec.containers[0].resources.requests.memory`
- `$.spec.template.spec.containers[0].securityContext.runAsGroup`
- `$.spec.template.spec.containers[0].securityContext.runAsNonRoot`
- `$.spec.template.spec.containers[0].securityContext.runAsUser`
- `$.spec.template.spec.containers[0].securityContext.seLinuxOptions`
- `$.spec.template.spec.containers[0].securityContext.seccompProfile`
- `$.spec.template.spec.containers[0].startupProbe`
- `$.spec.template.spec.containers[0].volumeMounts.length`
- `$.spec.template.spec.volumes.length`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 6 | 1 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -35,8 +35,10 @@
         checksum/scripts: a15ec11723913fe6b7a2d05034d9e614cff4699f39974a1f878c3a5046b1b6a8
         checksum/secret: 9d1459bcda4afe94cda889ac3a1f1739712bc936d92d8b725e7fbdd4346a7b0e
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       securityContext:
         fsGroup: 1001
         fsGroupChangePolicy: Always
+        runAsUser: 10001
         supplementalGroups: []
         sysctls: []
```

# case_125 · Deployment `my-lemmy-pictrs`
*px_large_chain_secpatch · proposed repair from px_large_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container pictrs: securityContext
- container pictrs: resources
- container pictrs: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (18):** review these by hand if they are needed

- `$.metadata.annotations`
- `$.metadata.namespace`
- `$.spec.strategy.rollingUpdate`
- `$.spec.strategy.type`
- `$.spec.template.spec.containers[0].env.length`
- `$.spec.template.spec.containers[0].env[0].name`
- `$.spec.template.spec.containers[0].env[0].value`
- `$.spec.template.spec.containers[0].env[0].valueFrom`
- `$.spec.template.spec.containers[0].env[1].name`
- `$.spec.template.spec.containers[0].env[1].value`
- `$.spec.template.spec.containers[0].env[2].name`
- `$.spec.template.spec.containers[0].env[2].value`
- `$.spec.template.spec.containers[0].env[3].name`
- `$.spec.template.spec.containers[0].env[4].name`
- `$.spec.template.spec.containers[0].env[4].value`
- `$.spec.template.spec.containers[0].envFrom`
- `$.spec.template.spec.containers[0].volumeMounts.length`
- `$.spec.template.spec.volumes.length`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 15 | 1 |
| kics | 19 | 4 |
| kubescape | 23 | 7 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -23,4 +23,5 @@
       annotations:
         checksum/config: e8f4b58277ded1f72aa7e45d2248a4bbd9580b3d7a5966aa2f17ad1b3756ca18
+        seccomp.security.alpha.kubernetes.io/pod: docker/default
       labels:
         app.kubernetes.io/name: lemmy
@@ -29,10 +30,20 @@
     spec:
       serviceAccountName: default
-      securityContext: {}
+      securityContext:
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
       containers:
       - name: pictrs
-        securityContext: {}
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
         image: asonix/pictrs:0.4.0-beta.19
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         env:
         - name: PICTRS__API_KEY
@@ -77,7 +88,14 @@
           mountPath: /mnt/media
           subPath: media
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
       volumes:
       - name: data
         persistentVolumeClaim:
           claimName: my-lemmy-pictrs
+      automountServiceAccountToken: false
```

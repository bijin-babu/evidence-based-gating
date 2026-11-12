# case_084 · StatefulSet `my-spinnaker-redis-master`
*px_large_chain_secpatch · proposed repair from px_large_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container my-spinnaker-redis: securityContext
- container my-spinnaker-redis: resources
- container my-spinnaker-redis: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (23):** review these by hand if they are needed

- `$.metadata.labels.app.kubernetes.io/component`
- `$.metadata.labels.app.kubernetes.io/instance`
- `$.metadata.labels.app.kubernetes.io/managed-by`
- `$.metadata.labels.app.kubernetes.io/name`
- `$.metadata.labels.app.kubernetes.io/version`
- `$.metadata.namespace`
- `$.spec.template.metadata.labels.app.kubernetes.io/component`
- `$.spec.template.metadata.labels.app.kubernetes.io/instance`
- `$.spec.template.metadata.labels.app.kubernetes.io/managed-by`
- `$.spec.template.metadata.labels.app.kubernetes.io/name`
- `$.spec.template.metadata.labels.app.kubernetes.io/version`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers[0].env[1].name`
- `$.spec.template.spec.containers[0].env[1].value`
- `$.spec.template.spec.containers[0].env[1].valueFrom`
- `$.spec.template.spec.containers[0].volumeMounts.length`
- `$.spec.template.spec.volumes.length`
- `$.spec.volumeClaimTemplates[0].metadata.labels.app.kubernetes.io/component`
- `$.spec.volumeClaimTemplates[0].metadata.labels.app.kubernetes.io/instance`
- `$.spec.volumeClaimTemplates[0].metadata.labels.app.kubernetes.io/managed-by`
- `$.spec.volumeClaimTemplates[0].metadata.labels.app.kubernetes.io/name`
- `$.spec.volumeClaimTemplates[0].metadata.labels.app.kubernetes.io/version`
- `$.spec.volumeClaimTemplates[0].spec.selector`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 16 | 2 |
| kics | 19 | 7 |
| kubescape | 22 | 7 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -26,14 +26,26 @@
         checksum/configmap: 3edf0ac765ad79c8c1ec8857c06d5712f20067683c423a9e7c5ad47edda5e05c
         checksum/secret: cceceab4dce3df1ab534c7a7d3c3f2ff42e3f157afb975d1e2cc6b29ad52b3c9
+        seccomp.security.alpha.kubernetes.io/pod: docker/default
     spec:
       securityContext:
         fsGroup: 1001
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          localhostProfile: docker/default
+          type: Localhost
       serviceAccountName: default
       containers:
       - name: my-spinnaker-redis
         image: docker.io/bitnami/redis:5.0.7-debian-10-r0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
-          runAsUser: 1001
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
         command:
         - /bin/bash
@@ -83,5 +95,11 @@
             - -c
             - /health/ping_readiness_local.sh 5
-        resources: null
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 100m
+            memory: 256Mi
         volumeMounts:
         - name: health
```

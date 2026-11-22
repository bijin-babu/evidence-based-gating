# case_063 · StatefulSet `my-outline-redis-master`
*px_large2_together_secpatch · proposed repair from px_large2_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container redis: securityContext
- container redis: resources
- container redis: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (3):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.affinity.podAntiAffinity.preferredDuringSchedulingIgnoredDuringExecution[0].podAffinityTerm.namespaces[0]`
- `$.spec.template.spec.containers[0].env[2].value`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 15 | 1 |
| kics | 21 | 8 |
| kubescape | 24 | 12 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.cpu` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.memory` | security setting |
| `$.spec.template.spec.containers[0].resources.requests.cpu` | security setting |
| `$.spec.template.spec.containers[0].resources.requests.memory` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -34,7 +34,9 @@
         checksum/scripts: 29da8f02be3589383b98842b7819fb69e8364567ef4c04245cf97f627e775072
         checksum/secret: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       securityContext:
         fsGroup: 1001
+        runAsUser: 10001
       serviceAccountName: my-outline-redis
       affinity:
@@ -57,7 +59,12 @@
       - name: redis
         image: docker.io/bitnami/redis:6.2.6-debian-10-r0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
-          runAsUser: 1001
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsUser: 10001
         command:
         - /bin/bash
@@ -102,6 +109,10 @@
             - /health/ping_readiness_local.sh 1
         resources:
-          limits: {}
-          requests: {}
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
         volumeMounts:
         - name: start-scripts
@@ -134,4 +145,5 @@
       - name: tmp
         emptyDir: {}
+      automountServiceAccountToken: false
   volumeClaimTemplates:
   - metadata:
```

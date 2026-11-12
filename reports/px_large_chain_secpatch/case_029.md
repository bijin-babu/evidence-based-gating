# case_029 · StatefulSet `my-keydb`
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
- container keydb: securityContext
- container keydb: resources
- container keydb: imagePullPolicy
- annotation container.apparmor.security.beta.kubernetes.io/keydb
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (4):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.volumeClaimTemplates.length`
- `$.spec.volumeClaimTemplates[0].metadata.annotations`
- `$.spec.volumeClaimTemplates[0].metadata.labels`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 14 | 1 |
| kics | 21 | 6 |
| kubescape | 21 | 7 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations.container.apparmor.security.beta.kubernetes.io/keydb` | security setting |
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
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -20,4 +20,6 @@
       annotations:
         checksum/secret-utils: 64522b126d5aadc998e3d4343a8355be4851950b9180d8df35d415aef8b3b4d7
+        container.apparmor.security.beta.kubernetes.io/keydb: runtime/default
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         helm.sh/chart: keydb-0.48.0
@@ -46,5 +48,5 @@
       - name: keydb
         image: eqalpha/keydb:x86_64_v6.3.2
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         command:
         - /utils/server.sh
@@ -87,6 +89,19 @@
             - -c
             - /health/ping_readiness_local.sh 1
-        resources: {}
-        securityContext: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 100m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
         volumeMounts:
         - name: health
@@ -98,5 +113,9 @@
           readOnly: true
       imagePullSecrets: []
-      securityContext: {}
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       volumes:
       - name: health
@@ -111,4 +130,5 @@
           - key: server.sh
             path: server.sh
+      automountServiceAccountToken: false
   volumeClaimTemplates:
   - metadata:
```

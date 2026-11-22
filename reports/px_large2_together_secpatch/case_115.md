# case_115 · StatefulSet `my-logstash-logstash`
*px_large2_together_secpatch · proposed repair from px_large2_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container logstash: securityContext
- container logstash: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod
- annotation container.security.kubernetes.io/apparmor

**Skipped – proposed by the LLM but NOT applied (2):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.metadata.name`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 9 | 1 |
| kics | 12 | 5 |
| kubescape | 14 | 7 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seLinuxOptions` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -26,9 +26,15 @@
         heritage: Helm
         release: my-logstash
-      annotations: null
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
+        container.security.kubernetes.io/apparmor: localhost/logstash
     spec:
       securityContext:
         fsGroup: 1000
         runAsUser: 1000
+        seLinuxOptions:
+          level: s0
+        seccompProfile:
+          type: RuntimeDefault
       affinity:
         podAntiAffinity:
@@ -46,11 +52,13 @@
       - name: logstash
         securityContext:
+          allowPrivilegeEscalation: false
           capabilities:
             drop:
             - ALL
+          readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
         image: docker.elastic.co/logstash/logstash:8.5.1
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         livenessProbe:
           failureThreshold: 3
@@ -85,2 +93,3 @@
           value: -Xmx1g -Xms1g
         volumeMounts: null
+      automountServiceAccountToken: false
```

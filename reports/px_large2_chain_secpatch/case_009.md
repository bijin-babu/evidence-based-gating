# case_009 · Deployment `my-lgtm-distributed-loki-distributor`
*px_large2_chain_secpatch · proposed repair from px_large2_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container distributor: resources
- container distributor: imagePullPolicy
- annotation container.apparmor.security.beta.kubernetes.io/distributor
- annotation seccomp.security.alpha.kubernetes.io/container

**Skipped – proposed by the LLM but NOT applied (2):** review these by hand if they are needed

- `$.metadata.annotations`
- `$.metadata.namespace`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 8 | 1 |
| kics | 13 | 3 |
| kubescape | 19 | 7 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations.container.apparmor.security.beta.kubernetes.io/distributor` | security setting |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/container` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.securityContext.seLinuxOptions` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -28,4 +28,6 @@
       annotations:
         checksum/config: da20f85404d1ed3c006ea0b2ab6c1b4d7335f23b8c3ff84f36114a722d868500
+        container.apparmor.security.beta.kubernetes.io/distributor: runtime/default
+        seccomp.security.alpha.kubernetes.io/container: runtime/default
       labels:
         app.kubernetes.io/name: loki
@@ -40,9 +42,13 @@
         runAsNonRoot: true
         runAsUser: 10001
+        seLinuxOptions:
+          level: s0
+        seccompProfile:
+          type: RuntimeDefault
       terminationGracePeriodSeconds: 30
       containers:
       - name: distributor
         image: docker.io/grafana/loki:2.9.6
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - -config.file=/etc/loki/config/config.yaml
@@ -80,5 +86,11 @@
         - name: runtime-config
           mountPath: /var/loki-runtime
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 1Gi
+          requests:
+            cpu: 200m
+            memory: 512Mi
       affinity:
         podAntiAffinity:
@@ -106,2 +118,3 @@
         configMap:
           name: my-lgtm-distributed-loki-runtime
+      automountServiceAccountToken: false
```

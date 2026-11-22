# case_064 · Deployment `my-pihole`
*px_large2_checkov_only_secpatch · proposed repair from px_large2_checkov_only_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container pihole: securityContext
- container pihole: resources
- container pihole: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (3):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.containers[0].volumeMounts.length`
- `$.spec.template.spec.volumes.length`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 16 | 2 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.privileged` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -28,4 +28,5 @@
         checksum.config.dnsmasqConfig: f3aacb08b14a7f8e61385c5d0c704dfab1d8b1ce0efc5e22487a7e4194fb4f8
         checksum.config.staticDhcpConfig: 01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app: pihole
@@ -54,7 +55,13 @@
           value: 8.8.8.8;8.8.4.4
         image: pihole/pihole:2024.07.0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
-          privileged: false
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
         ports:
         - containerPort: 80
@@ -98,5 +105,8 @@
           name: custom-dnsmasq
           subPath: addn-hosts
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
       volumes:
       - name: config
@@ -106,2 +116,5 @@
           name: my-pihole-custom-dnsmasq
         name: custom-dnsmasq
+      securityContext:
+        runAsUser: 10000
+      automountServiceAccountToken: false
```

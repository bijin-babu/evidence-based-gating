# case_070 · Deployment `my-kubeshark-hub`
*px_large2_chain_secpatch · proposed repair from px_large2_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container hub: securityContext
- annotation container.apparmor.security.beta.kubernetes.io/hub
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (7):** review these by hand if they are needed

- `$.metadata.annotations`
- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers[0].image`
- `$.spec.template.spec.volumes.length`
- `$.spec.template.spec.volumes[0].projected.sources[0].secret.optional`
- `$.spec.template.spec.volumes[0].projected.sources[1].secret.optional`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 13 | 1 |
| kics | 16 | 3 |
| kubescape | 15 | 8 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -28,4 +28,7 @@
         app.kubernetes.io/version: 52.3.82
         app.kubernetes.io/managed-by: Helm
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/hub: runtime/default
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       dnsPolicy: ClusterFirstWithHostNet
@@ -81,4 +84,12 @@
           mountPath: /etc/saml/x509
           readOnly: true
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
       volumes:
       - name: saml-x509-volume
@@ -95,2 +106,7 @@
               - key: AUTH_SAML_X509_KEY
                 path: kubeshark.key
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 1000
+        seccompProfile:
+          type: RuntimeDefault
```

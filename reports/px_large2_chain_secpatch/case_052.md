# case_052 · Deployment `my-prometheus-adapter`
*px_large2_chain_secpatch · proposed repair from px_large2_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container prometheus-adapter: resources
- container prometheus-adapter: imagePullPolicy
- annotation container.apparmor.security.beta.kubernetes.io/prometheus-adapter

**Skipped – proposed by the LLM but NOT applied (4):** review these by hand if they are needed

- `$.metadata.annotations`
- `$.metadata.namespace`
- `$.spec.template.metadata.name`
- `$.spec.template.spec.automountServiceAccountToken`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 9 | 1 |
| kics | 12 | 3 |
| kubescape | 17 | 8 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations.container.apparmor.security.beta.kubernetes.io/prometheus-adapter` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -36,4 +36,5 @@
       annotations:
         checksum/config: 4cd3569af0c2167ef983ab10d9801f056574ab2b65680fc8d54eaf98e20ec79a
+        container.apparmor.security.beta.kubernetes.io/prometheus-adapter: runtime/default
     spec:
       serviceAccountName: my-prometheus-adapter
@@ -41,5 +42,5 @@
       - name: prometheus-adapter
         image: registry.k8s.io/prometheus-adapter/prometheus-adapter:v0.12.0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - /adapter
@@ -83,4 +84,11 @@
         - mountPath: /tmp
           name: tmp
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
       nodeSelector: {}
       affinity: {}
@@ -88,4 +96,6 @@
       securityContext:
         fsGroup: 10001
+        runAsNonRoot: true
+        runAsUser: 10001
       tolerations: []
       volumes:
```

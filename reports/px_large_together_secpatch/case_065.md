# case_065 · Deployment `istio-sidecar-injector`
*px_large_together_secpatch · proposed repair from px_large_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: False |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container sidecar-injector-webhook: securityContext
- container sidecar-injector-webhook: resources
- container sidecar-injector-webhook: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (9):** review these by hand if they are needed

- `$.apiVersion`
- `$.metadata.namespace`
- `$.spec.template.spec.affinity.nodeAffinity.preferredDuringSchedulingIgnoredDuringExecution[0].preference.weight`
- `$.spec.template.spec.affinity.nodeAffinity.preferredDuringSchedulingIgnoredDuringExecution[0].weight`
- `$.spec.template.spec.affinity.nodeAffinity.preferredDuringSchedulingIgnoredDuringExecution[1].preference.weight`
- `$.spec.template.spec.affinity.nodeAffinity.preferredDuringSchedulingIgnoredDuringExecution[1].weight`
- `$.spec.template.spec.affinity.nodeAffinity.preferredDuringSchedulingIgnoredDuringExecution[2].preference.weight`
- `$.spec.template.spec.affinity.nodeAffinity.preferredDuringSchedulingIgnoredDuringExecution[2].weight`
- `$.spec.template.spec.automountServiceAccountToken`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 17 | 1 |
| kics | 20 | 4 |
| kubescape | 0 | 9 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests.memory` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -20,4 +20,5 @@
         sidecar.istio.io/inject: 'false'
         scheduler.alpha.kubernetes.io/critical-pod: ''
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       serviceAccountName: istio-sidecar-injector-service-account
@@ -25,5 +26,5 @@
       - name: sidecar-injector-webhook
         image: gcr.io/istio-release/sidecar_injector:release-1.0-latest-daily
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - --caCertFile=/etc/istio/certs/root-cert.pem
@@ -63,6 +64,18 @@
           periodSeconds: 4
         resources:
+          limits:
+            cpu: 100m
+            memory: 100Mi
           requests:
             cpu: 10m
+            memory: 50Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
       volumes:
       - name: config-volume
@@ -111,2 +124,7 @@
                 values:
                 - s390x
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
```

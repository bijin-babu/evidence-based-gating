# case_149 · Deployment `istio-galley`
*px_large2_chain_secpatch · proposed repair from px_large2_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: False |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container galley: securityContext
- container galley: resources
- container galley: imagePullPolicy
- annotation container.security.kubernetes.io/seccomp

**Skipped – proposed by the LLM but NOT applied (5):** review these by hand if they are needed

- `$.apiVersion`
- `$.metadata.namespace`
- `$.spec.template.metadata.labels.app`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.volumes[0].secret.secretName`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 17 | 1 |
| kics | 20 | 4 |
| kubescape | 0 | 8 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations.container.security.kubernetes.io/seccomp` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests.memory` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -24,4 +24,5 @@
         sidecar.istio.io/inject: 'false'
         scheduler.alpha.kubernetes.io/critical-pod: ''
+        container.security.kubernetes.io/seccomp: runtime/default
     spec:
       serviceAccountName: istio-galley-service-account
@@ -29,5 +30,5 @@
       - name: galley
         image: gcr.io/istio-release/galley:release-1.0-latest-daily
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         ports:
         - containerPort: 443
@@ -72,6 +73,20 @@
           periodSeconds: 5
         resources:
+          limits:
+            cpu: 100m
+            memory: 200Mi
           requests:
             cpu: 10m
+            memory: 100Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+          seLinuxOptions:
+            level: s0
       volumes:
       - name: certs
@@ -114,2 +129,7 @@
                 values:
                 - s390x
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
```

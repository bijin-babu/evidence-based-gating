# case_130 · Deployment `kyverno-admission-controller`
*px_large2_together_secpatch · proposed repair from px_large2_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container kyverno: securityContext
- container kyverno: resources
- container kyverno: readinessProbe
- container kyverno: imagePullPolicy
- container kyverno-pre: securityContext
- container kyverno-pre: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (3):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.replicas`
- `$.spec.template.spec.automountServiceAccountToken`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 8 | 1 |
| kics | 10 | 4 |
| kubescape | 14 | 7 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.failureThreshold` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.initialDelaySeconds` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.periodSeconds` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.cpu` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.initContainers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -51,5 +51,5 @@
       - name: kyverno-pre
         image: ghcr.io/kyverno/kyvernopre:v1.12.5
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - --loggingFormat=text
@@ -70,4 +70,5 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
+          runAsUser: 10000
           seccompProfile:
             type: RuntimeDefault
@@ -94,5 +95,5 @@
       - name: kyverno
         image: ghcr.io/kyverno/kyverno:v1.12.5
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - --caSecretName=my-kyverno-svc.default.svc.kyverno-tls-ca
@@ -122,4 +123,5 @@
         resources:
           limits:
+            cpu: 500m
             memory: 384Mi
           requests:
@@ -134,4 +136,5 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
+          runAsUser: 10000
           seccompProfile:
             type: RuntimeDefault
@@ -183,11 +186,11 @@
           timeoutSeconds: 5
         readinessProbe:
-          failureThreshold: 6
+          failureThreshold: 3
           httpGet:
             path: /health/readiness
             port: 9443
             scheme: HTTPS
-          initialDelaySeconds: 5
-          periodSeconds: 10
+          initialDelaySeconds: 10
+          periodSeconds: 30
           successThreshold: 1
           timeoutSeconds: 5
@@ -198,2 +201,7 @@
       - name: sigstore
         emptyDir: {}
+      securityContext:
+        fsGroup: 2000
+        runAsGroup: 3000
+        runAsNonRoot: true
+        runAsUser: 10000
```

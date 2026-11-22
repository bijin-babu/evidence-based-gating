# case_061 · StatefulSet `my-sonarqube-postgresql`
*px_large2_checkov_only_secpatch · proposed repair from px_large2_checkov_only_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container my-sonarqube-postgresql: securityContext
- container my-sonarqube-postgresql: readinessProbe
- container my-sonarqube-postgresql: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (11):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.affinity.podAntiAffinity.preferredDuringSchedulingIgnoredDuringExecution[0].podAffinityTerm.namespaces[0]`
- `$.spec.template.spec.containers[0].env[4].name`
- `$.spec.template.spec.containers[0].env[4].value`
- `$.spec.template.spec.containers[0].env[4].valueFrom`
- `$.spec.template.spec.containers[0].env[6].name`
- `$.spec.template.spec.containers[0].env[6].value`
- `$.spec.template.spec.containers[0].env[6].valueFrom`
- `$.spec.template.spec.containers[0].envFrom`
- `$.spec.template.spec.containers[0].volumeMounts.length`
- `$.spec.template.spec.volumes.length`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 7 | 1 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.failureThreshold` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.initialDelaySeconds` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.periodSeconds` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.successThreshold` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.timeoutSeconds` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -49,9 +49,10 @@
       securityContext:
         fsGroup: 1001
+        runAsUser: 10001
       automountServiceAccountToken: false
       containers:
       - name: my-sonarqube-postgresql
         image: docker.io/bitnami/postgresql:11.14.0-debian-10-r22
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         resources:
           limits:
@@ -66,6 +67,7 @@
             drop:
             - ALL
+          readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10001
           seccompProfile:
             type: RuntimeDefault
@@ -136,9 +138,4 @@
 
               '
-          initialDelaySeconds: 5
-          periodSeconds: 10
-          timeoutSeconds: 5
-          successThreshold: 1
-          failureThreshold: 6
         volumeMounts:
         - name: dshm
```

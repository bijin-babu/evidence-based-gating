# case_034 · DaemonSet `my-node-feature-discovery-worker`
*px_large2_chain_secpatch · proposed repair from px_large2_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container worker: securityContext
- container worker: resources
- container worker: livenessProbe
- container worker: readinessProbe
- container worker: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (4):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.revisionHistoryLimit`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.updateStrategy`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 8 | 1 |
| kics | 13 | 6 |
| kubescape | 16 | 8 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe.grpc` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe.tcpSocket` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.grpc` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.tcpSocket` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.cpu` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.fsGroup` | security setting |
| `$.spec.template.spec.securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |
| `$.spec.template.spec.securityContext.supplementalGroups` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -27,5 +27,13 @@
       dnsPolicy: ClusterFirstWithHostNet
       serviceAccountName: my-node-feature-discovery-worker
-      securityContext: {}
+      securityContext:
+        fsGroup: 2000
+        runAsGroup: 3000
+        runAsNonRoot: true
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
+        supplementalGroups:
+        - 4000
       containers:
       - name: worker
@@ -37,15 +45,16 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
+          runAsUser: 10001
         image: registry.k8s.io/nfd/node-feature-discovery:v0.16.4
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         livenessProbe:
-          grpc:
+          initialDelaySeconds: 10
+          tcpSocket:
             port: 8082
-          initialDelaySeconds: 10
         readinessProbe:
           failureThreshold: 10
-          grpc:
+          initialDelaySeconds: 5
+          tcpSocket:
             port: 8082
-          initialDelaySeconds: 5
         env:
         - name: NODE_NAME
@@ -63,4 +72,5 @@
         resources:
           limits:
+            cpu: 100m
             memory: 512Mi
           requests:
```

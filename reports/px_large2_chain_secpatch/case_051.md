# case_051 · StatefulSet `my-lgtm-distributed-tempo-ingester`
*px_large2_chain_secpatch · proposed repair from px_large2_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container ingester: securityContext
- container ingester: resources
- container ingester: livenessProbe
- container ingester: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (2):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.automountServiceAccountToken`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 10 | 2 |
| kics | 16 | 6 |
| kubescape | 20 | 9 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -36,8 +36,12 @@
       annotations:
         checksum/config: 5937d3fd0d51b0563bdd04e7b50efd339667159366c569ee5eee86a433d9b6fa
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       serviceAccountName: my-lgtm-distributed-tempo
       securityContext:
         fsGroup: 1000
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       enableServiceLinks: false
       initContainers: []
@@ -48,5 +52,5 @@
         - -mem-ballast-size-mbs=1024
         image: docker.io/grafana/tempo:2.5.0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         name: ingester
         ports:
@@ -63,5 +67,11 @@
           initialDelaySeconds: 30
           timeoutSeconds: 1
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 1Gi
+          requests:
+            cpu: 250m
+            memory: 512Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -72,5 +82,5 @@
           runAsGroup: 1000
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /conf
@@ -80,4 +90,10 @@
         - mountPath: /var/tempo
           name: data
+        livenessProbe:
+          httpGet:
+            path: /alive
+            port: http-metrics
+          initialDelaySeconds: 30
+          timeoutSeconds: 1
       terminationGracePeriodSeconds: 300
       topologySpreadConstraints:
```

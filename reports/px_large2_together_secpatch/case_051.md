# case_051 · StatefulSet `my-lgtm-distributed-tempo-ingester`
*px_large2_together_secpatch · proposed repair from px_large2_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container ingester: securityContext
- container ingester: resources
- container ingester: livenessProbe
- container ingester: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (1):** review these by hand if they are needed

- `$.metadata.namespace`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 10 | 1 |
| kics | 16 | 5 |
| kubescape | 20 | 7 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seccompProfile` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -36,8 +36,10 @@
       annotations:
         checksum/config: 5937d3fd0d51b0563bdd04e7b50efd339667159366c569ee5eee86a433d9b6fa
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       serviceAccountName: my-lgtm-distributed-tempo
       securityContext:
         fsGroup: 1000
+        runAsUser: 10000
       enableServiceLinks: false
       initContainers: []
@@ -48,5 +50,5 @@
         - -mem-ballast-size-mbs=1024
         image: docker.io/grafana/tempo:2.5.0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         name: ingester
         ports:
@@ -63,5 +65,11 @@
           initialDelaySeconds: 30
           timeoutSeconds: 1
-        resources: {}
+        resources:
+          limits:
+            cpu: 1
+            memory: 2Gi
+          requests:
+            cpu: 500m
+            memory: 1Gi
         securityContext:
           allowPrivilegeEscalation: false
@@ -72,5 +80,7 @@
           runAsGroup: 1000
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
+          seccompProfile:
+            type: RuntimeDefault
         volumeMounts:
         - mountPath: /conf
@@ -80,4 +90,10 @@
         - mountPath: /var/tempo
           name: data
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: http-metrics
+          initialDelaySeconds: 60
+          periodSeconds: 10
       terminationGracePeriodSeconds: 300
       topologySpreadConstraints:
@@ -124,2 +140,3 @@
       - name: data
         emptyDir: {}
+      automountServiceAccountToken: false
```

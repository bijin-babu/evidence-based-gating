# case_124 · Deployment `my-mimir-distributed-nginx`
*px_large_chain_secpatch · proposed repair from px_large_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod automountServiceAccountToken = false
- container nginx: securityContext
- container nginx: resources
- container nginx: livenessProbe
- container nginx: imagePullPolicy
- annotation container.apparmor.security.beta.kubernetes.io/nginx

**Skipped – proposed by the LLM but NOT applied (4):** review these by hand if they are needed

- `$.metadata.annotations.container.apparmor.security.beta.kubernetes.io/nginx`
- `$.metadata.namespace`
- `$.spec.+  networkPolicy`
- `$.spec.template.metadata.namespace`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 8 | 1 |
| kics | 13 | 3 |
| kubescape | 18 | 7 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations.container.apparmor.security.beta.kubernetes.io/nginx` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -28,4 +28,5 @@
       annotations:
         checksum/config: f772324916387e0e455ba92f5a9e919723e52e0bcb86fec3dc2f389fe98025c7
+        container.apparmor.security.beta.kubernetes.io/nginx: runtime/default
       labels:
         helm.sh/chart: mimir-distributed-5.4.1
@@ -49,5 +50,5 @@
       - name: nginx
         image: docker.io/nginxinc/nginx-unprivileged:1.25-alpine
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         ports:
         - name: http-metric
@@ -66,4 +67,6 @@
             - ALL
           readOnlyRootFilesystem: true
+          seccompProfile:
+            type: RuntimeDefault
         volumeMounts:
         - name: config
@@ -74,5 +77,17 @@
         - name: docker-entrypoint-d-override
           mountPath: /docker-entrypoint.d
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
+        livenessProbe:
+          httpGet:
+            path: /
+            port: http-metric
+          initialDelaySeconds: 30
+          periodSeconds: 10
       topologySpreadConstraints:
       - maxSkew: 1
@@ -92,2 +107,3 @@
       - name: docker-entrypoint-d-override
         emptyDir: {}
+      automountServiceAccountToken: false
```

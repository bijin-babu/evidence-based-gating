# case_024 · Deployment `my-lgtm-distributed-loki-gateway`
*px_large_together_secpatch · proposed repair from px_large_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container nginx: securityContext
- container nginx: resources
- container nginx: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (4):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.metadata.annotations.pod-security.kubernetes.io/audit`
- `$.spec.template.metadata.annotations.pod-security.kubernetes.io/enforce`
- `$.spec.template.metadata.annotations.pod-security.kubernetes.io/warn`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 9 | 1 |
| kics | 13 | 4 |
| kubescape | 19 | 7 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -24,4 +24,5 @@
       annotations:
         checksum/config: cd33fed478cdf471bec3aa602a7975c44da43e5a8a319aa477ab9a30322d3c7e
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app.kubernetes.io/name: loki
@@ -34,10 +35,12 @@
         runAsGroup: 101
         runAsNonRoot: true
-        runAsUser: 101
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
       terminationGracePeriodSeconds: 30
       containers:
       - name: nginx
         image: docker.io/nginxinc/nginx-unprivileged:1.20.2-alpine
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         ports:
         - name: http
@@ -61,4 +64,5 @@
             - ALL
           readOnlyRootFilesystem: true
+          runAsUser: 10001
         volumeMounts:
         - name: config
@@ -68,5 +72,11 @@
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
       affinity:
         podAntiAffinity:
@@ -95,2 +105,3 @@
       - name: docker-entrypoint-d-override
         emptyDir: {}
+      automountServiceAccountToken: false
```

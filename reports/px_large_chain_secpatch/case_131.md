# case_131 · Deployment `my-kubernetes-dashboard-web`
*px_large_chain_secpatch · proposed repair from px_large_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container kubernetes-dashboard-web: securityContext
- container kubernetes-dashboard-web: livenessProbe
- container kubernetes-dashboard-web: readinessProbe
- container kubernetes-dashboard-web: imagePullPolicy
- annotation container.apparmor.security.beta.kubernetes.io/kubernetes-dashboard-web

**Skipped – proposed by the LLM but NOT applied (3):** review these by hand if they are needed

- `$.metadata.annotations`
- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 9 | 1 |
| kics | 11 | 3 |
| kubescape | 12 | 7 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seLinuxOptions` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -30,10 +30,11 @@
         app.kubernetes.io/version: 1.4.0
         app.kubernetes.io/component: web
-      annotations: null
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/kubernetes-dashboard-web: runtime/default
     spec:
       containers:
       - name: kubernetes-dashboard-web
         image: docker.io/kubernetesui/dashboard-web:1.4.0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - --namespace=default
@@ -64,5 +65,5 @@
           readOnlyRootFilesystem: true
           runAsGroup: 2001
-          runAsUser: 1001
+          runAsUser: 10001
         resources:
           limits:
@@ -72,7 +73,21 @@
             cpu: 100m
             memory: 200Mi
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8000
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8000
+          initialDelaySeconds: 30
+          periodSeconds: 10
       automountServiceAccountToken: true
       securityContext:
         runAsNonRoot: true
+        seLinuxOptions:
+          level: sandbox
         seccompProfile:
           type: RuntimeDefault
```

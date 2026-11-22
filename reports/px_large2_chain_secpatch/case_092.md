# case_092 · Deployment `my-kube-state-metrics`
*px_large2_chain_secpatch · proposed repair from px_large2_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- container kube-state-metrics: resources
- container kube-state-metrics: livenessProbe
- container kube-state-metrics: readinessProbe
- container kube-state-metrics: imagePullPolicy
- annotation container.apparmor.security.beta.kubernetes.io/kube-state-metrics

**Skipped – proposed by the LLM but NOT applied (2):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 7 | 1 |
| kics | 12 | 3 |
| kubescape | 16 | 7 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe.httpGet.httpHeaders` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.httpGet.httpHeaders` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -31,4 +31,6 @@
         app.kubernetes.io/instance: my-kube-state-metrics
         app.kubernetes.io/version: 2.13.0
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/kube-state-metrics: runtime/default
     spec:
       automountServiceAccountToken: true
@@ -47,5 +49,5 @@
         - --port=8080
         - --resources=certificatesigningrequests,configmaps,cronjobs,daemonsets,deployments,endpoints,horizontalpodautoscalers,ingresses,jobs,leases,limitranges,mutatingwebhookconfigurations,namespaces,networkpolicies,nodes,persistentvolumeclaims,persistentvolumes,poddisruptionbudgets,pods,replicasets,replicationcontrollers,resourcequotas,secrets,services,statefulsets,storageclasses,validatingwebhookconfigurations,volumeattachments
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         image: registry.k8s.io/kube-state-metrics/kube-state-metrics:v2.13.0
         ports:
@@ -55,5 +57,4 @@
           failureThreshold: 3
           httpGet:
-            httpHeaders: null
             path: /livez
             port: 8080
@@ -66,5 +67,4 @@
           failureThreshold: 3
           httpGet:
-            httpHeaders: null
             path: /readyz
             port: 8080
@@ -74,5 +74,11 @@
           successThreshold: 1
           timeoutSeconds: 5
-        resources: {}
+        resources:
+          limits:
+            cpu: 100m
+            memory: 200Mi
+          requests:
+            cpu: 50m
+            memory: 100Mi
         securityContext:
           allowPrivilegeEscalation: false
```

# case_123 · Deployment `my-metricbeat-kube-state-metrics`
*px_large2_chain_secpatch · proposed repair from px_large2_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container kube-state-metrics: securityContext
- container kube-state-metrics: resources
- container kube-state-metrics: imagePullPolicy
- annotation container.apparmor.security.beta.kubernetes.io/kube-state-metrics

**Skipped – proposed by the LLM but NOT applied (3):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers[0].annotations`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 15 | 1 |
| kics | 18 | 3 |
| kubescape | 21 | 7 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -28,4 +28,6 @@
         app.kubernetes.io/instance: my-metricbeat
         app.kubernetes.io/version: 2.4.1
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/kube-state-metrics: runtime/default
     spec:
       hostNetwork: false
@@ -34,4 +36,5 @@
         fsGroup: 65534
         runAsGroup: 65534
+        runAsNonRoot: true
         runAsUser: 65534
       containers:
@@ -41,5 +44,5 @@
         - --resources=certificatesigningrequests,configmaps,cronjobs,daemonsets,deployments,endpoints,horizontalpodautoscalers,ingresses,jobs,limitranges,mutatingwebhookconfigurations,namespaces,networkpolicies,nodes,persistentvolumeclaims,persistentvolumes,poddisruptionbudgets,pods,replicasets,replicationcontrollers,resourcequotas,secrets,services,statefulsets,storageclasses,validatingwebhookconfigurations,volumeattachments
         - --telemetry-port=8081
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         image: k8s.gcr.io/kube-state-metrics/kube-state-metrics:v2.4.1
         ports:
@@ -58,2 +61,17 @@
           initialDelaySeconds: 5
           timeoutSeconds: 5
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          seccompProfile:
+            type: RuntimeDefault
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 100m
+            memory: 256Mi
```

# case_043 · Deployment `gatekeeper-audit`
*px_large2_chain_secpatch · proposed repair from px_large2_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container manager: securityContext
- container manager: resources
- container manager: imagePullPolicy
- annotation container.apparmor.security.beta.kubernetes.io/manager

**Skipped – proposed by the LLM but NOT applied (5):** review these by hand if they are needed

- `$.metadata.annotations`
- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers[0].env[0].valueFrom.fieldRef.apiVersion`
- `$.spec.template.spec.containers[0].env[2].valueFrom.fieldRef.apiVersion`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 7 | 1 |
| kics | 10 | 3 |
| kubescape | 13 | 7 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.cpu` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seLinuxOptions` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -26,5 +26,6 @@
   template:
     metadata:
-      annotations: null
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/manager: runtime/default
       labels:
         helm.sh/chart: gatekeeper-3.17.1
@@ -89,5 +90,5 @@
         - name: OTEL_RESOURCE_ATTRIBUTES
           value: k8s.pod.name=$(POD_NAME),k8s.namespace.name=$(NAMESPACE),k8s.container.name=$(CONTAINER_NAME)
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         livenessProbe:
           httpGet:
@@ -110,4 +111,5 @@
         resources:
           limits:
+            cpu: 500m
             memory: 512Mi
           requests:
@@ -115,6 +117,4 @@
             memory: 512Mi
         securityContext:
-          seccompProfile:
-            type: RuntimeDefault
           allowPrivilegeEscalation: false
           capabilities:
@@ -124,5 +124,9 @@
           runAsGroup: 999
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
+          seLinuxOptions:
+            level: s0
+          seccompProfile:
+            type: RuntimeDefault
         volumeMounts:
         - mountPath: /certs
@@ -139,4 +143,5 @@
       securityContext:
         fsGroup: 999
+        runAsUser: 10000
         supplementalGroups:
         - 999
```

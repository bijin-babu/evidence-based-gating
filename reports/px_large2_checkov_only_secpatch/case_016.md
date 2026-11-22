# case_016 · StatefulSet `my-step-certificates`
*px_large2_checkov_only_secpatch · proposed repair from px_large2_checkov_only_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container step-certificates: securityContext
- container step-certificates: resources
- container step-certificates: imagePullPolicy
- container step-certificates-init: securityContext
- container step-certificates-init: resources
- container step-certificates-init: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (2):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.containers[0].env[0].value`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 13 | 1 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities.add` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.initContainers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[0].resources` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.fsGroup` | security setting |
| `$.spec.template.spec.securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -22,9 +22,11 @@
         app.kubernetes.io/name: step-certificates
         app.kubernetes.io/instance: my-step-certificates
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       initContainers:
       - name: step-certificates-init
         image: busybox:latest
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         command:
         - sleep
@@ -37,14 +39,23 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
+        resources:
+          limits:
+            cpu: 100m
+            memory: 128Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
       securityContext:
-        fsGroup: 1000
-        runAsGroup: 1000
+        fsGroup: 10000
+        runAsGroup: 10000
         runAsNonRoot: true
-        runAsUser: 1000
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       containers:
       - name: step-certificates
         image: cr.step.sm/smallstep/step-ca:0.26.2
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         command:
         - /usr/local/bin/step-ca
@@ -73,15 +84,19 @@
             port: 9000
             scheme: HTTPS
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
         securityContext:
           allowPrivilegeEscalation: false
           capabilities:
-            add:
-            - NET_BIND_SERVICE
             drop:
             - ALL
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
         volumeMounts:
         - name: certs
@@ -113,4 +128,5 @@
         secret:
           secretName: my-step-certificates-ca-password
+      automountServiceAccountToken: false
   volumeClaimTemplates:
   - metadata:
```

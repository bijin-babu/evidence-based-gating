# case_016 · StatefulSet `my-step-certificates`
*px_large2_baseline_secpatch · proposed repair from px_large2_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container step-certificates: securityContext
- container step-certificates: resources
- container step-certificates: imagePullPolicy
- container step-certificates-init: securityContext
- container step-certificates-init: resources
- container step-certificates-init: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (3):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.containers[0].env[0].value`
- `$.spec.template.spec.volumes.length`

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities.add` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.initContainers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[0].resources` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -26,5 +26,5 @@
       - name: step-certificates-init
         image: busybox:latest
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         command:
         - sleep
@@ -37,14 +37,18 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
+        resources:
+          requests:
+            memory: 64Mi
+            cpu: 50m
       securityContext:
         fsGroup: 1000
         runAsGroup: 1000
         runAsNonRoot: true
-        runAsUser: 1000
+        runAsUser: 10000
       containers:
       - name: step-certificates
         image: cr.step.sm/smallstep/step-ca:0.26.2
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         command:
         - /usr/local/bin/step-ca
@@ -73,15 +77,19 @@
             port: 9000
             scheme: HTTPS
-        resources: {}
+        resources:
+          requests:
+            memory: 128Mi
+            cpu: 100m
+          limits:
+            memory: 256Mi
+            cpu: 500m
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
```

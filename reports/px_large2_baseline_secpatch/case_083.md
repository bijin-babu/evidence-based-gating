# case_083 · Deployment `my-headlamp`
*px_large2_baseline_secpatch · proposed repair from px_large2_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container headlamp: securityContext
- container headlamp: resources
- container headlamp: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (2):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -20,7 +20,10 @@
         app.kubernetes.io/name: headlamp
         app.kubernetes.io/instance: my-headlamp
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       serviceAccountName: my-headlamp
-      securityContext: {}
+      securityContext:
+        runAsUser: 10000
       containers:
       - name: headlamp
@@ -29,7 +32,12 @@
           runAsGroup: 101
           runAsNonRoot: true
-          runAsUser: 100
+          runAsUser: 10000
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
         image: ghcr.io/headlamp-k8s/headlamp:v0.25.1
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         env: null
         args:
@@ -48,3 +56,6 @@
             path: /
             port: http
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
```

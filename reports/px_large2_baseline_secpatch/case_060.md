# case_060 · Deployment `my-snapshot-controller`
*px_large2_baseline_secpatch · proposed repair from px_large2_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container snapshot-controller: securityContext
- container snapshot-controller: resources
- container snapshot-controller: imagePullPolicy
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
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -21,7 +21,10 @@
         app.kubernetes.io/name: snapshot-controller
         app.kubernetes.io/instance: my-snapshot-controller
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       serviceAccountName: my-snapshot-controller
-      securityContext: {}
+      securityContext:
+        runAsUser: 10000
       containers:
       - name: snapshot-controller
@@ -32,7 +35,8 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
+          allowPrivilegeEscalation: false
         image: registry.k8s.io/sig-storage/snapshot-controller:v8.1.0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - --http-endpoint=:8080
@@ -58,5 +62,8 @@
             fieldRef:
               fieldPath: metadata.namespace
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
       hostNetwork: false
       dnsPolicy: ClusterFirst
```

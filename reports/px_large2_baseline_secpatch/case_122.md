# case_122 · Deployment `my-jaeger-query`
*px_large2_baseline_secpatch · proposed repair from px_large2_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container my-jaeger-query: securityContext
- container my-jaeger-query: resources
- container my-jaeger-query: imagePullPolicy
- container my-jaeger-agent-sidecar: securityContext
- container my-jaeger-agent-sidecar: resources
- container my-jaeger-agent-sidecar: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (3):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.containers[0].volumeMounts`
- `$.spec.template.spec.volumes`

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[1].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[1].resources` | security setting |
| `$.spec.template.spec.containers[1].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[1].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[1].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[1].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[1].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -23,12 +23,23 @@
         app.kubernetes.io/instance: my-jaeger
         app.kubernetes.io/component: query
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
-      securityContext: {}
+      securityContext:
+        runAsUser: 10000
+        runAsNonRoot: true
       serviceAccountName: my-jaeger-query
       containers:
       - name: my-jaeger-query
-        securityContext: {}
+        securityContext:
+          allowPrivilegeEscalation: false
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
+          capabilities:
+            drop:
+            - ALL
         image: jaegertracing/jaeger-query:1.53.0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args: null
         env:
@@ -62,5 +73,11 @@
           containerPort: 16687
           protocol: TCP
-        resources: {}
+        resources:
+          requests:
+            cpu: 100m
+            memory: 256Mi
+          limits:
+            cpu: 500m
+            memory: 512Mi
         volumeMounts: null
         livenessProbe:
@@ -73,7 +90,14 @@
             port: admin
       - name: my-jaeger-agent-sidecar
-        securityContext: {}
+        securityContext:
+          allowPrivilegeEscalation: false
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
+          capabilities:
+            drop:
+            - ALL
         image: jaegertracing/jaeger-agent:1.53.0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args: null
         env:
@@ -84,5 +108,11 @@
           containerPort: 14271
           protocol: TCP
-        resources: null
+        resources:
+          requests:
+            cpu: 50m
+            memory: 128Mi
+          limits:
+            cpu: 200m
+            memory: 256Mi
         volumeMounts: null
         livenessProbe:
@@ -97,2 +127,3 @@
       restartPolicy: Always
       volumes: null
+      automountServiceAccountToken: false
```

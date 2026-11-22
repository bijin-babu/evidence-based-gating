# case_099 · Deployment `kubewatcher`
*px_large2_checkov_only_secpatch · proposed repair from px_large2_checkov_only_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container kubewatcher: securityContext
- container kubewatcher: resources
- container kubewatcher: livenessProbe
- container kubewatcher: readinessProbe
- container kubewatcher: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (2):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 15 | 1 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext.fsGroup` | security setting |
| `$.spec.template.spec.securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -15,14 +15,14 @@
       labels:
         svc: kubewatcher
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       securityContext:
-        fsGroup: 10001
-        runAsGroup: 10001
-        runAsNonRoot: true
-        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
       containers:
       - name: kubewatcher
         image: ghcr.io/fission/fission-bundle:v1.20.4
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         command:
         - /fission-bundle
@@ -58,6 +58,31 @@
         - name: OTEL_PROPAGATORS
           value: tracecontext,baggage
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
         terminationMessagePath: /dev/termination-log
         terminationMessagePolicy: File
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          fsGroup: 10001
+          readOnlyRootFilesystem: true
+          runAsGroup: 10001
+          runAsNonRoot: true
+          runAsUser: 10001
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 3
+          periodSeconds: 3
+        readinessProbe:
+          httpGet:
+            path: /ready
+            port: 8080
+          initialDelaySeconds: 3
+          periodSeconds: 3
       serviceAccountName: fission-kubewatcher
```

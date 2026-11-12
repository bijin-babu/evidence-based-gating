# case_048 · Deployment `my-jaeger-operator`
*px_large_chain_secpatch · proposed repair from px_large_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container my-jaeger-operator: securityContext
- container my-jaeger-operator: resources
- container my-jaeger-operator: livenessProbe
- container my-jaeger-operator: readinessProbe
- container my-jaeger-operator: imagePullPolicy
- annotation container.apparmor.security.beta.kubernetes.io/my-jaeger-operator

**Skipped – proposed by the LLM but NOT applied (7):** review these by hand if they are needed

- `$.metadata.annotations`
- `$.metadata.labels.app.kubernetes.io/version`
- `$.metadata.namespace`
- `$.spec.template.metadata.labels.app.kubernetes.io/version`
- `$.spec.template.metadata.name`
- `$.spec.template.spec.+   networkPolicy`
- `$.spec.template.spec.automountServiceAccountToken`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 1 |
| kics | 22 | 3 |
| kubescape | 24 | 8 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -19,4 +19,6 @@
         app.kubernetes.io/name: jaeger-operator
         app.kubernetes.io/instance: my-jaeger-operator
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/my-jaeger-operator: runtime/default
     spec:
       serviceAccountName: my-jaeger-operator
@@ -24,5 +26,5 @@
       - name: my-jaeger-operator
         image: jaegertracing/jaeger-operator:1.57.0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         ports:
         - containerPort: 8383
@@ -54,5 +56,31 @@
         - name: OPERATOR_NAME
           value: my-jaeger-operator
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8383
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        readinessProbe:
+          httpGet:
+            path: /ready
+            port: 8383
+          initialDelaySeconds: 5
+          periodSeconds: 10
       volumes:
       - name: cert
@@ -60,2 +88,7 @@
           defaultMode: 420
           secretName: jaeger-operator-service-cert
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
```

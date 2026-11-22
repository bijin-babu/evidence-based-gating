# case_140 · Deployment `my-grafana-agent-operator`
*px_large2_chain_secpatch · proposed repair from px_large2_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container grafana-agent-operator: securityContext
- container grafana-agent-operator: resources
- container grafana-agent-operator: livenessProbe
- container grafana-agent-operator: readinessProbe
- container grafana-agent-operator: imagePullPolicy
- annotation container.apparmor.security.beta.kubernetes.io/grafana-agent-operator

**Skipped – proposed by the LLM but NOT applied (5):** review these by hand if they are needed

- `$.metadata.annotations`
- `$.metadata.namespace`
- `$.spec.template.metadata.labels.app.kubernetes.io/component`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.networkPolicy`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 20 | 1 |
| kics | 22 | 3 |
| kubescape | 24 | 8 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -22,4 +22,6 @@
         app.kubernetes.io/name: grafana-agent-operator
         app.kubernetes.io/instance: my-grafana-agent-operator
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/grafana-agent-operator: runtime/default
     spec:
       serviceAccountName: my-grafana-agent-operator
@@ -27,5 +29,39 @@
       - name: grafana-agent-operator
         image: docker.io/grafana/agent-operator:v0.43.0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - --kubelet-service=default/kubelet
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 15
+          periodSeconds: 20
+        readinessProbe:
+          httpGet:
+            path: /ready
+            port: 8080
+          initialDelaySeconds: 15
+          periodSeconds: 20
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10001
+        seLinuxOptions:
+          level: s0
+        seccompProfile:
+          type: RuntimeDefault
```

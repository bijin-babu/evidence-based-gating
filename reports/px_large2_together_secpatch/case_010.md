# case_010 · Deployment `my-prometheus-cloudwatch-exporter`
*px_large2_together_secpatch · proposed repair from px_large2_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container prometheus-cloudwatch-exporter: securityContext
- container prometheus-cloudwatch-exporter: resources
- container prometheus-cloudwatch-exporter: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (3):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.serviceAccount`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 13 | 1 |
| kics | 18 | 4 |
| kubescape | 22 | 8 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext.fsGroup` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -23,4 +23,5 @@
         checksum/config: e8760bf79fab4bf94eeb677c45f5d1b9ef9398f2cbd65e4329b7fe3f22515c0d
         checksum/secrets: 3566fdbd26da0ca1d3064e5302aedb9a65a1d527d706ec544191b84164cd2f52
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       containers:
@@ -32,5 +33,5 @@
               fieldPath: status.podIP
         image: prom/cloudwatch-exporter:v0.15.5
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         ports:
         - name: container-port
@@ -55,11 +56,26 @@
           successThreshold: 1
           failureThreshold: 3
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
         volumeMounts:
         - name: vol-prometheus-cloudwatch-exporter
           mountPath: /config
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 65534
       securityContext:
-        fsGroup: 65534
-        runAsUser: 65534
+        runAsNonRoot: true
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccount: my-prometheus-cloudwatch-exporter
       serviceAccountName: my-prometheus-cloudwatch-exporter
```

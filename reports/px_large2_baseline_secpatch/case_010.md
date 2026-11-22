# case_010 · Deployment `my-prometheus-cloudwatch-exporter`
*px_large2_baseline_secpatch · proposed repair from px_large2_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container prometheus-cloudwatch-exporter: securityContext
- container prometheus-cloudwatch-exporter: resources
- container prometheus-cloudwatch-exporter: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (2):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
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
@@ -55,11 +56,22 @@
           successThreshold: 1
           failureThreshold: 3
-        resources: {}
+        resources:
+          limits:
+            memory: 500Mi
+            cpu: 500m
         volumeMounts:
         - name: vol-prometheus-cloudwatch-exporter
           mountPath: /config
+        securityContext:
+          allowPrivilegeEscalation: false
+          readOnlyRootFilesystem: true
+          capabilities:
+            drop:
+            - ALL
       securityContext:
         fsGroup: 65534
         runAsUser: 65534
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccount: my-prometheus-cloudwatch-exporter
       serviceAccountName: my-prometheus-cloudwatch-exporter
```

# case_084 · StatefulSet `my-lgtm-distributed-mimir-ingester`
*px_large2_chain_secpatch · proposed repair from px_large2_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container ingester: securityContext
- container ingester: resources
- container ingester: livenessProbe
- container ingester: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (2):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.metadata.namespace`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 8 | 1 |
| kics | 14 | 7 |
| kubescape | 15 | 7 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].securityContext.annotations` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seLinuxOptions` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seccompProfile` | security setting |
| `$.spec.template.spec.securityContext.seLinuxOptions` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -53,4 +53,9 @@
         runAsNonRoot: true
         runAsUser: 10001
+        seLinuxOptions:
+          level: s0
+          role: system_r
+          type: svirt_lxc_net_t
+          user: system_u
         seccompProfile:
           type: RuntimeDefault
@@ -80,5 +85,5 @@
       - name: ingester
         image: grafana/mimir:2.12.0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - -target=ingester
@@ -106,5 +111,10 @@
           containerPort: 7946
           protocol: TCP
-        livenessProbe: null
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: http-metrics
+          initialDelaySeconds: 30
+          periodSeconds: 10
         readinessProbe:
           httpGet:
@@ -113,8 +123,15 @@
           initialDelaySeconds: 60
         resources:
+          limits:
+            cpu: 100m
+            memory: 1Gi
           requests:
             cpu: 20m
             memory: 512Mi
         securityContext:
+          annotations:
+            apparmor.security.beta.kubernetes.io/defaultProfileName: runtime/default
+            seccomp.security.alpha.kubernetes.io/allowedProfileNames: runtime/default
+            seccomp.security.alpha.kubernetes.io/defaultProfileName: runtime/default
           allowPrivilegeEscalation: false
           capabilities:
@@ -122,6 +139,15 @@
             - ALL
           readOnlyRootFilesystem: true
+          seLinuxOptions:
+            level: s0
+            role: system_r
+            type: svirt_lxc_net_t
+            user: system_u
+          seccompProfile:
+            localhostProfile: profiles/default-profile.json
+            type: RuntimeDefault
         env:
         - name: JAEGER_REPORTER_MAX_QUEUE_SIZE
           value: '1000'
         envFrom: null
+      automountServiceAccountToken: false
```

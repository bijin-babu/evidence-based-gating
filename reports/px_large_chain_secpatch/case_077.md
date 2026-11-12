# case_077 · Job `my-mimir-distributed-smoke-test`
*px_large_chain_secpatch · proposed repair from px_large_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container smoke-test: securityContext
- container smoke-test: resources
- container smoke-test: livenessProbe
- container smoke-test: readinessProbe
- container smoke-test: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (8):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.annotations`
- `$.spec.template.spec.containers[0].args[3]`
- `$.spec.template.spec.containers[0].args[4]`
- `$.spec.template.spec.hostIPC`
- `$.spec.template.spec.hostNetwork`
- `$.spec.template.spec.hostPID`
- `$.spec.template.spec.shareProcessNamespace`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 14 | 1 |
| kics | 17 | 4 |
| kubescape | 21 | 7 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext.fsGroup` | security setting |
| `$.spec.template.spec.securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seLinuxOptions` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -30,15 +30,14 @@
       serviceAccountName: my-mimir-distributed
       securityContext:
-        fsGroup: 10001
-        runAsGroup: 10001
-        runAsNonRoot: true
-        runAsUser: 10001
-        seccompProfile:
-          type: RuntimeDefault
+        fsGroup: 2000
+        runAsGroup: 3000
+        runAsUser: 1000
+        seLinuxOptions:
+          level: sandbox
       initContainers: []
       containers:
       - name: smoke-test
         image: grafana/mimir:2.13.0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - -target=continuous-test
@@ -52,4 +51,36 @@
         - -server.http-listen-port=8080
         volumeMounts: null
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
+          seLinuxOptions:
+            level: sandbox
+          seccompProfile:
+            type: RuntimeDefault
+        resources:
+          limits:
+            cpu: '1'
+            memory: 512Mi
+          requests:
+            cpu: 500m
+            memory: 256Mi
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 5
+          periodSeconds: 10
+        readinessProbe:
+          httpGet:
+            path: /ready
+            port: 8080
+          initialDelaySeconds: 5
+          periodSeconds: 10
       restartPolicy: OnFailure
       volumes: null
+      automountServiceAccountToken: false
```

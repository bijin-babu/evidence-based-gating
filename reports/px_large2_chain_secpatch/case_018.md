# case_018 · StatefulSet `bytebase`
*px_large2_chain_secpatch · proposed repair from px_large2_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container bytebase: securityContext
- container bytebase: resources
- container bytebase: readinessProbe
- annotation container.apparmor.security.beta.kubernetes.io/bytebase
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (17):** review these by hand if they are needed

- `$.metadata.labels.app.kubernetes.io/component`
- `$.metadata.labels.app.kubernetes.io/instance`
- `$.metadata.labels.app.kubernetes.io/name`
- `$.metadata.labels.app.kubernetes.io/part-of`
- `$.metadata.labels.pod-security.kubernetes.io/audit`
- `$.metadata.labels.pod-security.kubernetes.io/enforce`
- `$.metadata.labels.pod-security.kubernetes.io/warn`
- `$.metadata.namespace`
- `$.spec.template.metadata.labels.pod-security.kubernetes.io/audit`
- `$.spec.template.metadata.labels.pod-security.kubernetes.io/enforce`
- `$.spec.template.metadata.labels.pod-security.kubernetes.io/warn`
- `$.spec.template.spec.containers[0].args[0]`
- `$.spec.template.spec.containers[0].env.length`
- `$.spec.template.spec.containers[0].env[0].value`
- `$.spec.template.spec.containers[0].image`
- `$.spec.template.spec.containers[0].volumeMounts.length`
- `$.spec.template.spec.volumes.length`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 1 |
| kics | 23 | 4 |
| kubescape | 22 | 7 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -18,4 +18,7 @@
       labels:
         app: bytebase
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/bytebase: runtime/default
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       containers:
@@ -60,4 +63,26 @@
         - mountPath: /mnt/bytebase-shared-volume
           name: bytebase-shared-volume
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
+            memory: 1Gi
+          requests:
+            cpu: 250m
+            memory: 512Mi
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 30
+          periodSeconds: 30
+          timeoutSeconds: 5
       volumes:
       - name: bytebase-volume
@@ -65,2 +90,9 @@
       - name: bytebase-shared-volume
         emptyDir: {}
+      securityContext:
+        fsGroup: 2000
+        runAsNonRoot: true
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
+      automountServiceAccountToken: false
```

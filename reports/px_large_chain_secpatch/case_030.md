# case_030 · StatefulSet `my-concourse-worker`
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
- container my-concourse-worker: securityContext
- container my-concourse-worker: resources
- container my-concourse-worker: readinessProbe
- container my-concourse-worker: imagePullPolicy
- container my-concourse-worker-init-rm: securityContext
- container my-concourse-worker-init-rm: resources
- container my-concourse-worker-init-rm: imagePullPolicy
- annotation container.apparmor.security.beta.kubernetes.io/my-concourse-worker
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (7):** review these by hand if they are needed

- `$.metadata.labels.app.kubernetes.io/instance`
- `$.metadata.labels.app.kubernetes.io/managed-by`
- `$.metadata.labels.app.kubernetes.io/name`
- `$.metadata.labels.app.kubernetes.io/part-of`
- `$.metadata.labels.app.kubernetes.io/version`
- `$.metadata.namespace`
- `$.spec.template.spec.initContainers[0].args[1]`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 19 | 1 |
| kics | 23 | 7 |
| kubescape | 22 | 8 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations.container.apparmor.security.beta.kubernetes.io/my-concourse-worker` | security setting |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.privileged` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.initContainers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[0].resources` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.privileged` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -22,4 +22,6 @@
       annotations:
         checksum/secrets: 1708fb0fec40ca61bad918eecf154c41685313c65f18fa0666ce5197d12c6e67
+        container.apparmor.security.beta.kubernetes.io/my-concourse-worker: runtime/default
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       serviceAccountName: my-concourse-worker
@@ -28,7 +30,14 @@
       - name: my-concourse-worker-init-rm
         image: concourse/concourse:7.11.2
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
-          privileged: true
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          privileged: false
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
         command:
         - /bin/bash
@@ -42,8 +51,15 @@
         - name: concourse-work-dir
           mountPath: /concourse-work-dir
+        resources:
+          limits:
+            cpu: 100m
+            memory: 512Mi
+          requests:
+            cpu: 50m
+            memory: 256Mi
       containers:
       - name: my-concourse-worker
         image: concourse/concourse:7.11.2
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - worker
@@ -113,9 +129,19 @@
           containerPort: 8888
         resources:
+          limits:
+            cpu: 200m
+            memory: 1Gi
           requests:
             cpu: 100m
             memory: 512Mi
         securityContext:
-          privileged: true
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          privileged: false
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
         volumeMounts:
         - name: concourse-keys
@@ -127,4 +153,12 @@
           mountPath: /pre-stop-hook.sh
           subPath: pre-stop-hook.sh
+        readinessProbe:
+          failureThreshold: 3
+          httpGet:
+            path: /
+            port: worker-hc
+          initialDelaySeconds: 5
+          periodSeconds: 10
+          timeoutSeconds: 1
       affinity:
         podAntiAffinity:
@@ -150,4 +184,10 @@
           - key: worker-key
             path: worker_key
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+      automountServiceAccountToken: false
   volumeClaimTemplates:
   - metadata:
```

# case_030 · StatefulSet `my-concourse-worker`
*px_large_baseline_secpatch · proposed repair from px_large_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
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
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (1):** review these by hand if they are needed

- `$.metadata.namespace`

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.privileged` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.initContainers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[0].resources` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.privileged` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -22,4 +22,5 @@
       annotations:
         checksum/secrets: 1708fb0fec40ca61bad918eecf154c41685313c65f18fa0666ce5197d12c6e67
+        seccomp.security.alpha.kubernetes.io/pod: docker/default
     spec:
       serviceAccountName: my-concourse-worker
@@ -28,7 +29,10 @@
       - name: my-concourse-worker-init-rm
         image: concourse/concourse:7.11.2
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
-          privileged: true
+          privileged: false
+          capabilities:
+            drop:
+            - ALL
         command:
         - /bin/bash
@@ -42,8 +46,12 @@
         - name: concourse-work-dir
           mountPath: /concourse-work-dir
+        resources:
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
@@ -116,6 +124,14 @@
             cpu: 100m
             memory: 512Mi
+          limits:
+            cpu: 500m
+            memory: 1Gi
         securityContext:
-          privileged: true
+          allowPrivilegeEscalation: false
+          privileged: false
+          readOnlyRootFilesystem: true
+          capabilities:
+            drop:
+            - ALL
         volumeMounts:
         - name: concourse-keys
@@ -127,4 +143,11 @@
           mountPath: /pre-stop-hook.sh
           subPath: pre-stop-hook.sh
+        readinessProbe:
+          httpGet:
+            path: /
+            port: worker-hc
+          initialDelaySeconds: 10
+          periodSeconds: 15
+          timeoutSeconds: 3
       affinity:
         podAntiAffinity:
@@ -150,4 +173,10 @@
           - key: worker-key
             path: worker_key
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 1000
+        seccompProfile:
+          type: RuntimeDefault
+      automountServiceAccountToken: false
   volumeClaimTemplates:
   - metadata:
```

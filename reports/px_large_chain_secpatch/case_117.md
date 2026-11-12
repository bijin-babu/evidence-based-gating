# case_117 · DaemonSet `my-filebeat-filebeat`
*px_large_chain_secpatch · proposed repair from px_large_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container filebeat: securityContext
- container filebeat: livenessProbe
- container filebeat: readinessProbe
- container filebeat: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (19):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.metadata.labels.app.kubernetes.io/instance`
- `$.spec.template.metadata.labels.app.kubernetes.io/managed-by`
- `$.spec.template.metadata.labels.app.kubernetes.io/name`
- `$.spec.template.metadata.labels.app.kubernetes.io/version`
- `$.spec.template.metadata.labels.pod-security.kubernetes.io/audit`
- `$.spec.template.metadata.labels.pod-security.kubernetes.io/enforce`
- `$.spec.template.metadata.labels.pod-security.kubernetes.io/warn`
- `$.spec.template.metadata.name`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers[0].env.length`
- `$.spec.template.spec.containers[0].volumeMounts.length`
- `$.spec.template.spec.containers[0].volumeMounts[3].mountPath`
- `$.spec.template.spec.containers[0].volumeMounts[3].name`
- `$.spec.template.spec.volumes.length`
- `$.spec.template.spec.volumes[3].hostPath.path`
- `$.spec.template.spec.volumes[3].hostPath.readOnly`
- `$.spec.template.spec.volumes[3].hostPath.type`
- `$.spec.template.spec.volumes[3].name`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 15 | 1 |
| kics | 18 | 7 |
| kubescape | 19 | 12 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe.exec.command[2]` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe.failureThreshold` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe.initialDelaySeconds` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe.periodSeconds` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe.timeoutSeconds` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.exec.command[2]` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.failureThreshold` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.initialDelaySeconds` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.periodSeconds` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.timeoutSeconds` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -21,4 +21,5 @@
       annotations:
         configChecksum: 4b41884cef873b86e6e7772849426b067da247067ada7f5efa4437f1ab71e36
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       name: my-filebeat-filebeat
       labels:
@@ -57,5 +58,5 @@
       - name: filebeat
         image: docker.elastic.co/beats/filebeat:8.5.1
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - -e
@@ -67,13 +68,5 @@
             - sh
             - -c
-            - '#!/usr/bin/env bash -e
-
-              curl --fail 127.0.0.1:5066
-
-              '
-          failureThreshold: 3
-          initialDelaySeconds: 10
-          periodSeconds: 10
-          timeoutSeconds: 5
+            - curl --fail 127.0.0.1:5066
         readinessProbe:
           exec:
@@ -81,13 +74,5 @@
             - sh
             - -c
-            - '#!/usr/bin/env bash -e
-
-              filebeat test output
-
-              '
-          failureThreshold: 3
-          initialDelaySeconds: 10
-          periodSeconds: 10
-          timeoutSeconds: 5
+            - filebeat test output
         resources:
           limits:
@@ -118,6 +103,12 @@
         envFrom: []
         securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
           privileged: false
-          runAsUser: 0
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
         volumeMounts:
         - name: elasticsearch-master-certs
@@ -138,2 +129,6 @@
           mountPath: /var/run/docker.sock
           readOnly: true
+      securityContext:
+        fsGroup: 1000
+        runAsNonRoot: true
+        runAsUser: 1000
```

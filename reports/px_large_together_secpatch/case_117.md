# case_117 · DaemonSet `my-filebeat-filebeat`
*px_large_together_secpatch · proposed repair from px_large_together_secpatch/*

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

**Skipped – proposed by the LLM but NOT applied (13):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.metadata.name`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers[0].volumeMounts[0].readOnly`
- `$.spec.template.spec.containers[0].volumeMounts[5].mountPath`
- `$.spec.template.spec.containers[0].volumeMounts[5].name`
- `$.spec.template.spec.volumes[3].hostPath.type`
- `$.spec.template.spec.volumes[4].hostPath.type`
- `$.spec.template.spec.volumes[5].hostPath`
- `$.spec.template.spec.volumes[5].name`
- `$.spec.template.spec.volumes[5].secret`
- `$.spec.template.updateStrategy`
- `$.spec.updateStrategy`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 15 | 2 |
| kics | 18 | 8 |
| kubescape | 19 | 13 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe.exec.command[2]` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.exec.command[2]` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.privileged` | security setting |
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
+        seccomp.security.alpha.kubernetes.io/pod: docker/default
       name: my-filebeat-filebeat
       labels:
@@ -57,5 +58,5 @@
       - name: filebeat
         image: docker.elastic.co/beats/filebeat:8.5.1
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - -e
@@ -67,7 +68,5 @@
             - sh
             - -c
-            - '#!/usr/bin/env bash -e
-
-              curl --fail 127.0.0.1:5066
+            - 'curl --fail 127.0.0.1:5066
 
               '
@@ -81,7 +80,5 @@
             - sh
             - -c
-            - '#!/usr/bin/env bash -e
-
-              filebeat test output
+            - 'filebeat test output
 
               '
@@ -118,6 +115,11 @@
         envFrom: []
         securityContext:
-          privileged: false
-          runAsUser: 0
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
         volumeMounts:
         - name: elasticsearch-master-certs
@@ -138,2 +140,4 @@
           mountPath: /var/run/docker.sock
           readOnly: true
+      securityContext:
+        runAsUser: 10000
```

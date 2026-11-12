# case_146 · StatefulSet `my-graylog`
*px_large_chain_secpatch · proposed repair from px_large_chain_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- container graylog-server: securityContext
- container graylog-server: resources
- container graylog-server: imagePullPolicy
- container setup: securityContext
- container setup: resources
- container setup: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (8):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers[0].env.length`
- `$.spec.template.spec.containers[0].env[2].name`
- `$.spec.template.spec.containers[0].env[2].valueFrom.secretKeyRef.key`
- `$.spec.template.spec.containers[0].envFrom`
- `$.spec.template.spec.containers[0].volumeMounts.length`
- `$.spec.template.spec.volumes.length`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 16 | 2 |
| kics | 22 | 9 |
| kubescape | 17 | 10 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.memory` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.initContainers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[0].resources` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -27,5 +27,6 @@
         app.kubernetes.io/managed-by: Helm
         app.kubernetes.io/version: 5.2.6
-      annotations: null
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       serviceAccountName: my-graylog
@@ -33,8 +34,9 @@
         fsGroup: 1100
         fsGroupChangePolicy: Always
+        runAsUser: 10001
       initContainers:
       - name: setup
         image: alpine
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         command:
         - /bin/sh
@@ -48,13 +50,25 @@
           '
         securityContext:
-          runAsUser: 0
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsUser: 1100
         env: null
         volumeMounts:
         - name: journal
           mountPath: /usr/share/graylog/data/journal
+        resources:
+          limits:
+            cpu: 100m
+            memory: 100Mi
+          requests:
+            cpu: 50m
+            memory: 50Mi
       containers:
       - name: graylog-server
         image: graylog/graylog:5.2.6
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         command:
         - /entrypoint.sh
@@ -80,8 +94,11 @@
         securityContext:
           allowPrivilegeEscalation: false
-          readOnlyRootFilesystem: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
           runAsGroup: 1100
           runAsNonRoot: true
-          runAsUser: 1100
+          runAsUser: 10001
           seccompProfile:
             type: RuntimeDefault
@@ -92,4 +109,5 @@
           limits:
             cpu: '1'
+            memory: 16Gi
           requests:
             cpu: 200m
```

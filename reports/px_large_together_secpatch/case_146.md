# case_146 · StatefulSet `my-graylog`
*px_large_together_secpatch · proposed repair from px_large_together_secpatch/*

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

**Skipped – proposed by the LLM but NOT applied (4):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.automountServiceAccountToken`
- `$.spec.template.spec.containers[0].volumeMounts[2].readOnly`
- `$.spec.template.spec.volumes.length`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 16 | 3 |
| kics | 22 | 9 |
| kubescape | 17 | 11 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.memory` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seccompProfile.localhostProfile` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seccompProfile.type` | security setting |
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
@@ -33,8 +33,9 @@
         fsGroup: 1100
         fsGroupChangePolicy: Always
+        runAsUser: 10000
       initContainers:
       - name: setup
         image: alpine
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         command:
         - /bin/sh
@@ -48,13 +49,26 @@
           '
         securityContext:
-          runAsUser: 0
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+            - NET_RAW
+          readOnlyRootFilesystem: true
+          runAsUser: 1100
         env: null
         volumeMounts:
         - name: journal
           mountPath: /usr/share/graylog/data/journal
+        resources:
+          limits:
+            cpu: 100m
+            memory: 128Mi
+          requests:
+            cpu: 50m
+            memory: 64Mi
       containers:
       - name: graylog-server
         image: graylog/graylog:5.2.6
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         command:
         - /entrypoint.sh
@@ -80,10 +94,15 @@
         securityContext:
           allowPrivilegeEscalation: false
-          readOnlyRootFilesystem: false
+          capabilities:
+            drop:
+            - ALL
+            - NET_RAW
+          readOnlyRootFilesystem: true
           runAsGroup: 1100
           runAsNonRoot: true
-          runAsUser: 1100
+          runAsUser: 10000
           seccompProfile:
-            type: RuntimeDefault
+            type: Localhost
+            localhostProfile: profiles/default.json
         ports:
         - containerPort: 9000
@@ -92,4 +111,5 @@
           limits:
             cpu: '1'
+            memory: 16Gi
           requests:
             cpu: 200m
```

# case_109 · StatefulSet `my-camunda-platform-keycloak`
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
- container keycloak: securityContext
- container keycloak: resources
- container keycloak: imagePullPolicy
- container init-quarkus-directory: securityContext
- container init-quarkus-directory: resources
- container init-quarkus-directory: imagePullPolicy
- container copy-camunda-theme: securityContext
- container copy-camunda-theme: resources

**Skipped – proposed by the LLM but NOT applied (12):** review these by hand if they are needed

- `$.metadata.annotations`
- `$.metadata.namespace`
- `$.spec.template.spec.containers[0].env[0].valueFrom.fieldRef.apiVersion`
- `$.spec.template.spec.containers[0].env[2].name`
- `$.spec.template.spec.containers[0].env[2].value`
- `$.spec.template.spec.containers[0].env[2].valueFrom`
- `$.spec.template.spec.containers[0].env[3].name`
- `$.spec.template.spec.containers[0].env[3].value`
- `$.spec.template.spec.containers[0].env[3].valueFrom`
- `$.spec.template.spec.containers[0].volumeMounts.length`
- `$.spec.template.spec.initContainers[1].image`
- `$.spec.template.spec.volumes.length`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 12 | 1 |
| kics | 16 | 5 |
| kubescape | 21 | 10 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seLinuxOptions` | security setting |
| `$.spec.template.spec.initContainers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[0].resources` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.seLinuxOptions` | security setting |
| `$.spec.template.spec.initContainers[1].resources` | security setting |
| `$.spec.template.spec.initContainers[1].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.initContainers[1].securityContext.seLinuxOptions` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -38,5 +38,5 @@
     spec:
       serviceAccountName: my-camunda-platform-keycloak
-      automountServiceAccountToken: true
+      automountServiceAccountToken: false
       affinity:
         podAffinity: null
@@ -55,4 +55,7 @@
         fsGroupChangePolicy: Always
         runAsNonRoot: true
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
         supplementalGroups: []
         sysctls: []
@@ -61,5 +64,5 @@
       - name: init-quarkus-directory
         image: docker.io/bitnami/keycloak:23.0.7
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         command:
         - /bin/bash
@@ -78,7 +81,9 @@
           privileged: false
           readOnlyRootFilesystem: true
-          runAsGroup: 0
+          runAsGroup: 1001
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10001
+          seLinuxOptions:
+            level: s0
           seccompProfile:
             type: RuntimeDefault
@@ -90,4 +95,11 @@
           mountPath: /quarkus
           subPath: app-quarkus-dir
+        resources:
+          limits:
+            cpu: 100m
+            memory: 100Mi
+          requests:
+            cpu: 50m
+            memory: 50Mi
       - command:
         - sh
@@ -105,5 +117,7 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10001
+          seLinuxOptions:
+            level: s0
           seccompProfile:
             type: RuntimeDefault
@@ -111,8 +125,15 @@
         - mountPath: /mnt
           name: camunda-theme
+        resources:
+          limits:
+            cpu: 100m
+            memory: 100Mi
+          requests:
+            cpu: 50m
+            memory: 50Mi
       containers:
       - name: keycloak
         image: docker.io/bitnami/keycloak:23.0.7
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
           allowPrivilegeEscalation: false
@@ -122,7 +143,9 @@
           privileged: false
           readOnlyRootFilesystem: true
-          runAsGroup: 0
+          runAsGroup: 1001
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10001
+          seLinuxOptions:
+            level: s0
           seccompProfile:
             type: RuntimeDefault
@@ -191,4 +214,11 @@
         - mountPath: /opt/bitnami/keycloak/data/tmp
           name: data-tmp
+        resources:
+          limits:
+            cpu: 500m
+            memory: 1Gi
+          requests:
+            cpu: 250m
+            memory: 512Mi
       volumes:
       - name: empty-dir
```

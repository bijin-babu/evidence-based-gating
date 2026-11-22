# case_109 · StatefulSet `my-camunda-platform-keycloak`
*px_large2_baseline_secpatch · proposed repair from px_large2_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod automountServiceAccountToken = false
- container keycloak: securityContext
- container keycloak: resources
- container keycloak: imagePullPolicy
- container init-quarkus-directory: securityContext
- container init-quarkus-directory: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (12):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.containers[0].env.length`
- `$.spec.template.spec.containers[0].env[2].name`
- `$.spec.template.spec.containers[0].env[2].valueFrom.secretKeyRef.key`
- `$.spec.template.spec.containers[0].env[2].valueFrom.secretKeyRef.name`
- `$.spec.template.spec.containers[0].env[3].name`
- `$.spec.template.spec.containers[0].env[3].value`
- `$.spec.template.spec.containers[0].env[3].valueFrom`
- `$.spec.template.spec.containers[0].env[4].name`
- `$.spec.template.spec.containers[0].env[4].value`
- `$.spec.template.spec.containers[0].envFrom.length`
- `$.spec.template.spec.initContainers[1].image`

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.initContainers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.initContainers[0].securityContext.runAsGroup` | security setting |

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
@@ -61,5 +61,5 @@
       - name: init-quarkus-directory
         image: docker.io/bitnami/keycloak:23.0.7
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         command:
         - /bin/bash
@@ -78,5 +78,5 @@
           privileged: false
           readOnlyRootFilesystem: true
-          runAsGroup: 0
+          runAsGroup: 1001
           runAsNonRoot: true
           runAsUser: 1001
@@ -114,5 +114,5 @@
       - name: keycloak
         image: docker.io/bitnami/keycloak:23.0.7
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         securityContext:
           allowPrivilegeEscalation: false
@@ -122,5 +122,5 @@
           privileged: false
           readOnlyRootFilesystem: true
-          runAsGroup: 0
+          runAsGroup: 1001
           runAsNonRoot: true
           runAsUser: 1001
@@ -191,4 +191,11 @@
         - mountPath: /opt/bitnami/keycloak/data/tmp
           name: data-tmp
+        resources:
+          requests:
+            memory: 512Mi
+            cpu: 250m
+          limits:
+            memory: 1Gi
+            cpu: 500m
       volumes:
       - name: empty-dir
```

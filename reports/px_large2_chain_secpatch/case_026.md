# case_026 · StatefulSet `my-keycloakx`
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

**Skipped – proposed by the LLM but NOT applied (3):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.metadata.labels.app.kubernetes.io/component`
- `$.spec.template.spec.restartPolicy`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 13 | 1 |
| kics | 19 | 5 |
| kubescape | 22 | 8 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seLinuxOptions` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seccompProfile` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -32,8 +32,17 @@
       - name: keycloak
         securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
+          seLinuxOptions:
+            level: s0
+          seccompProfile:
+            type: RuntimeDefault
         image: quay.io/keycloak/keycloak:25.0.0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         env:
         - name: KC_HTTP_RELATIVE_PATH
@@ -85,9 +94,18 @@
           failureThreshold: 60
           periodSeconds: 5
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 1Gi
+          requests:
+            cpu: 250m
+            memory: 512Mi
         volumeMounts: null
       serviceAccountName: my-keycloakx
       securityContext:
         fsGroup: 1000
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       enableServiceLinks: true
       restartPolicy: Always
@@ -120,2 +138,3 @@
       terminationGracePeriodSeconds: 60
       volumes: null
+      automountServiceAccountToken: false
```

# case_026 · StatefulSet `my-keycloakx`
*px_large2_together_secpatch · proposed repair from px_large2_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container keycloak: securityContext
- container keycloak: resources
- container keycloak: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (1):** review these by hand if they are needed

- `$.metadata.namespace`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 13 | 1 |
| kics | 19 | 6 |
| kubescape | 22 | 10 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -25,4 +25,5 @@
         checksum/config-startup: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
         checksum/secrets: 44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a
+        seccomp.security.alpha.kubernetes.io/pod: docker/default
       labels:
         app.kubernetes.io/name: keycloakx
@@ -32,8 +33,13 @@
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
         image: quay.io/keycloak/keycloak:25.0.0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         env:
         - name: KC_HTTP_RELATIVE_PATH
@@ -85,9 +91,16 @@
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
       enableServiceLinks: true
       restartPolicy: Always
@@ -120,2 +133,3 @@
       terminationGracePeriodSeconds: 60
       volumes: null
+      automountServiceAccountToken: false
```

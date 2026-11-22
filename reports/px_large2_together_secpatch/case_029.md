# case_029 · Deployment `my-nextcloud`
*px_large2_together_secpatch · proposed repair from px_large2_together_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container nextcloud: securityContext
- container nextcloud: resources
- container nextcloud: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (8):** review these by hand if they are needed

- `$.metadata.namespace`
- `$.spec.template.spec.containers[0].volumeMounts[0].readOnly`
- `$.spec.template.spec.containers[0].volumeMounts[1].readOnly`
- `$.spec.template.spec.containers[0].volumeMounts[2].readOnly`
- `$.spec.template.spec.containers[0].volumeMounts[3].readOnly`
- `$.spec.template.spec.containers[0].volumeMounts[4].readOnly`
- `$.spec.template.spec.containers[0].volumeMounts[5].readOnly`
- `$.spec.template.spec.containers[0].volumeMounts[6].readOnly`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 16 | 2 |
| kics | 21 | 7 |
| kubescape | 23 | 11 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -28,9 +28,10 @@
         php-config-hash: 44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a
         hooks-hash: 9525c2748a6c7cd0e28ec740623d0b3fa5a75c83b51ccfd136bc89c76737b204
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       containers:
       - name: nextcloud
         image: nextcloud:29.0.6-apache
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         env:
         - name: SQLITE_DATABASE
@@ -78,5 +79,11 @@
           successThreshold: 1
           failureThreshold: 3
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 1Gi
+          requests:
+            cpu: 250m
+            memory: 512Mi
         volumeMounts:
         - name: nextcloud-main
@@ -101,4 +108,12 @@
           mountPath: /var/www/html/themes
           subPath: themes
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
       volumes:
       - name: nextcloud-main
@@ -106,2 +121,5 @@
       securityContext:
         fsGroup: 33
+        runAsNonRoot: true
+        runAsUser: 10000
+      automountServiceAccountToken: false
```

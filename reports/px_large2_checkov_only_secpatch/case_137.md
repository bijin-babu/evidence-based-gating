# case_137 · Deployment `my-haproxy`
*px_large2_checkov_only_secpatch · proposed repair from px_large2_checkov_only_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container haproxy: securityContext
- container haproxy: resources
- container haproxy: livenessProbe
- container haproxy: readinessProbe
- container haproxy: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (1):** review these by hand if they are needed

- `$.metadata.namespace`

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 17 | 1 |

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -24,8 +24,11 @@
       annotations:
         checksum/environment: 07c26528640d581f45a64590a4898de6c05be2292f004620ad884cb5af305e6c
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       serviceAccountName: my-haproxy
       terminationGracePeriodSeconds: 60
-      securityContext: {}
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
       dnsPolicy: ClusterFirst
       volumes:
@@ -36,5 +39,5 @@
       - name: haproxy
         image: haproxytech/haproxy-alpine:2.9.6
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - -f
@@ -51,4 +54,7 @@
           protocol: TCP
         resources:
+          limits:
+            cpu: 500m
+            memory: 256Mi
           requests:
             cpu: 250m
@@ -58,2 +64,23 @@
           mountPath: /usr/local/etc/haproxy/haproxy.cfg
           subPath: haproxy.cfg
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 80
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 80
+          initialDelaySeconds: 30
+          periodSeconds: 10
+      automountServiceAccountToken: false
```

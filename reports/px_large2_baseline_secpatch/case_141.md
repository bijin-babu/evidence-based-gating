# case_141 · Deployment `my-oauth2-proxy`
*px_large2_baseline_secpatch · proposed repair from px_large2_baseline_secpatch/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **ACCEPT** | only security settings changed |

## Security-only patch

**Applied (security settings taken from the LLM's proposal):**

- pod securityContext
- pod automountServiceAccountToken = false
- container oauth2-proxy: resources
- container oauth2-proxy: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (1):** review these by hand if they are needed

- `$.metadata.namespace`

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -38,9 +38,9 @@
     spec:
       serviceAccountName: my-oauth2-proxy
-      automountServiceAccountToken: true
+      automountServiceAccountToken: false
       containers:
       - name: oauth2-proxy
         image: quay.io/oauth2-proxy/oauth2-proxy:v7.6.0
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - --http-address=0.0.0.0:4180
@@ -87,5 +87,11 @@
           successThreshold: 1
           periodSeconds: 10
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
         volumeMounts:
         - mountPath: /etc/oauth2_proxy/oauth2_proxy.cfg
@@ -108,2 +114,6 @@
           name: my-oauth2-proxy
         name: configmain
+      securityContext:
+        runAsUser: 10001
+        runAsGroup: 2000
+        runAsNonRoot: true
```

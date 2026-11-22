# case_131 · Job `my-glasskube-operator-minio-post-job`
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
- container minio-make-user: securityContext
- container minio-make-user: resources
- container minio-make-user: imagePullPolicy
- annotation seccomp.security.alpha.kubernetes.io/pod

**Skipped – proposed by the LLM but NOT applied (1):** review these by hand if they are needed

- `$.metadata.namespace`

## What changed

| Path | Type |
|---|---|
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests.cpu` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -17,4 +17,6 @@
         app: minio-job
         release: my-glasskube-operator
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       restartPolicy: OnFailure
@@ -35,5 +37,5 @@
       - name: minio-make-user
         image: quay.io/minio/mc:RELEASE.2023-09-29T16-41-22Z
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         command:
         - /bin/sh
@@ -53,3 +55,21 @@
         resources:
           requests:
+            cpu: 100m
             memory: 128Mi
+          limits:
+            cpu: 200m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 1000
+        seccompProfile:
+          type: RuntimeDefault
+      automountServiceAccountToken: false
```

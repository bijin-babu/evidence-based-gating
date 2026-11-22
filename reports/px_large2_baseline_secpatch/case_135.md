# case_135 · StatefulSet `my-victoria-metrics-cluster-vmstorage`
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
- container vmstorage: securityContext
- container vmstorage: resources
- container vmstorage: imagePullPolicy

**Skipped – proposed by the LLM but NOT applied (1):** review these by hand if they are needed

- `$.metadata.namespace`

## What changed

| Path | Type |
|---|---|
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -27,9 +27,9 @@
         app.kubernetes.io/managed-by: Helm
     spec:
-      automountServiceAccountToken: true
+      automountServiceAccountToken: false
       containers:
       - name: vmstorage
         image: victoriametrics/vmstorage:v1.103.0-cluster
-        imagePullPolicy: IfNotPresent
+        imagePullPolicy: Always
         args:
         - --envflag.enable=true
@@ -64,6 +64,24 @@
         - name: vmstorage-volume
           mountPath: /storage
+        securityContext:
+          allowPrivilegeEscalation: false
+          readOnlyRootFilesystem: true
+          capabilities:
+            drop:
+            - ALL
+        resources:
+          requests:
+            cpu: 100m
+            memory: 256Mi
+          limits:
+            cpu: 500m
+            memory: 512Mi
       serviceAccountName: my-victoria-metrics-cluster
       terminationGracePeriodSeconds: 60
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 1000
+        seccompProfile:
+          type: RuntimeDefault
   volumeClaimTemplates:
   - apiVersion: v1
```

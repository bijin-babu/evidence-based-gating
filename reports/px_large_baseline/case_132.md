# case_132 · Job `my-kyverno-scale-to-zero`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 changed outside security settings: $.spec.template.metadata<br>P1 container command/args changed: $.spec.template.spec.containers[0].command[2]<br>P1 container image changed: $.spec.template.spec.containers[0].image |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].command[2]` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,6 +2,8 @@
 kind: Job
 metadata:
-  name: my-kyverno-scale-to-zero
-  namespace: default
+  annotations:
+    helm.sh/hook: pre-delete
+    helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded,hook-failed
+    helm.sh/hook-weight: '100'
   labels:
     app.kubernetes.io/component: hooks
@@ -11,25 +13,25 @@
     app.kubernetes.io/version: 3.2.6
     helm.sh/chart: kyverno-3.2.6
-  annotations:
-    helm.sh/hook: pre-delete
-    helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded,hook-failed
-    helm.sh/hook-weight: '100'
+  name: my-kyverno-scale-to-zero
+  namespace: kyverno
 spec:
   backoffLimit: 2
   template:
-    metadata: null
+    metadata:
+      labels:
+        app.kubernetes.io/component: hooks
+        app.kubernetes.io/instance: my-kyverno
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/part-of: my-kyverno
+        app.kubernetes.io/version: 3.2.6
+        helm.sh/chart: kyverno-3.2.6
     spec:
-      serviceAccount: kyverno-admission-controller
-      restartPolicy: Never
       containers:
-      - name: kubectl
-        image: bitnami/kubectl:1.28.5
-        imagePullPolicy: null
-        command:
+      - command:
         - /bin/bash
         - -c
         - 'set -euo pipefail
 
-          kubectl scale -n default deployment -l app.kubernetes.io/part-of=my-kyverno
+          kubectl scale -n kyverno deployment -l app.kubernetes.io/part-of=my-kyverno
           --replicas=0
 
@@ -39,4 +41,7 @@
 
           kubectl delete mutatingwebhookconfiguration -l webhook.kyverno.io/managed-by=kyverno'
+        image: bitnami/kubectl:1.28.5@sha256:abcdef1234567890
+        imagePullPolicy: Always
+        name: kubectl
         securityContext:
           allowPrivilegeEscalation: false
@@ -51,2 +56,18 @@
           seccompProfile:
             type: RuntimeDefault
+        resources:
+          requests:
+            memory: 64Mi
+            cpu: 250m
+          limits:
+            memory: 128Mi
+            cpu: 500m
+      restartPolicy: Never
+      serviceAccount: kyverno-admission-controller
+      automountServiceAccountToken: false
+      securityContext:
+        runAsUser: 65534
+        runAsGroup: 65534
+        runAsNonRoot: true
+        seccompProfile:
+          type: RuntimeDefault
```

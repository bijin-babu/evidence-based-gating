# case_073 · Job `my-hpe-csi-driver-pre-install`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 changed outside security settings: $.spec.template.metadata.name<br>P1 container command/args changed: $.spec.template.spec.containers[0].args[0]<br>P1 container image changed: $.spec.template.spec.containers[0].image |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].args[0]` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,30 +2,50 @@
 kind: Job
 metadata:
-  name: my-hpe-csi-driver-pre-install
-  labels:
-    app.kubernetes.io/name: my-hpe-csi-driver
   annotations:
     helm.sh/hook: pre-install,pre-upgrade
     helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded
+  labels:
+    app.kubernetes.io/name: my-hpe-csi-driver
+  name: my-hpe-csi-driver-pre-install
+  namespace: my-namespace
 spec:
   template:
     metadata:
-      name: my-hpe-csi-driver-pre-install
       labels:
         app.kubernetes.io/name: my-hpe-csi-driver
     spec:
-      restartPolicy: Never
       containers:
-      - name: pre-install
-        image: quay.io/hpestorage/csi-driver:v2.5.0
-        imagePullPolicy: IfNotPresent
-        command:
-        - /bin/sh
-        - -c
-        args:
+      - args:
         - 'echo "Validating Secret..."
-
 
           echo "Validation successful."
 
           '
+        command:
+        - /bin/sh
+        - -c
+        image: quay.io/hpestorage/csi-driver@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        name: pre-install
+        securityContext:
+          runAsNonRoot: true
+          runAsUser: 1000
+          capabilities:
+            drop:
+            - ALL
+          allowPrivilegeEscalation: false
+          readOnlyRootFilesystem: true
+        resources:
+          requests:
+            cpu: 100m
+            memory: 128Mi
+          limits:
+            cpu: 500m
+            memory: 256Mi
+      restartPolicy: Never
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 1000
+        seccompProfile:
+          type: RuntimeDefault
+      automountServiceAccountToken: false
```

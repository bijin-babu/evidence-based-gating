# case_130 · Job `secrets-store-csi-driver-keep-crds`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,17 +2,17 @@
 kind: Job
 metadata:
-  name: secrets-store-csi-driver-keep-crds
-  namespace: default
+  annotations:
+    helm.sh/hook: pre-upgrade
+    helm.sh/hook-delete-policy: hook-succeeded,before-hook-creation
+    helm.sh/hook-weight: '20'
   labels:
+    app: secrets-store-csi-driver
     app.kubernetes.io/instance: my-secrets-store-csi-driver
     app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: secrets-store-csi-driver
     app.kubernetes.io/version: 1.4.5
-    app: secrets-store-csi-driver
     helm.sh/chart: secrets-store-csi-driver-1.4.5
-  annotations:
-    helm.sh/hook: pre-upgrade
-    helm.sh/hook-weight: '20'
-    helm.sh/hook-delete-policy: hook-succeeded,before-hook-creation
+  name: secrets-store-csi-driver-keep-crds
+  namespace: my-custom-namespace
 spec:
   backoffLimit: 3
@@ -21,10 +21,6 @@
       name: my-secrets-store-csi-driver-keep-crds
     spec:
-      serviceAccountName: my-secrets-store-csi-driver-keep-crds
-      restartPolicy: Never
       containers:
-      - name: crds-keep
-        image: registry.k8s.io/csi-secrets-store/driver-crds:v1.4.5
-        args:
+      - args:
         - patch
         - crd
@@ -33,7 +29,32 @@
         - -p
         - '{"metadata":{"annotations": {"helm.sh/resource-policy": "keep"}}}'
-        imagePullPolicy: IfNotPresent
+        image: registry.k8s.io/csi-secrets-store/driver-crds@sha256:abcdef1234567890
+        imagePullPolicy: Always
+        name: crds-keep
+        resources:
+          requests:
+            cpu: 100m
+            memory: 128Mi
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
       nodeSelector:
         kubernetes.io/os: linux
+      restartPolicy: Never
+      serviceAccountName: my-secrets-store-csi-driver-keep-crds
       tolerations:
       - operator: Exists
+      securityContext:
+        runAsUser: 1000
+        runAsNonRoot: true
+        seccompProfile:
+          type: RuntimeDefault
+      automountServiceAccountToken: false
```

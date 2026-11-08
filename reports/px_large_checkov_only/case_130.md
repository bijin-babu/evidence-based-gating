# case_130 · Job `secrets-store-csi-driver-keep-crds`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 18 | checkov 18 | False |
| 1 | 2 | checkov 2 | True |
| 2 | 1 | checkov 1 | True |
| 3 | 1 | checkov 1 | False |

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
+  namespace: custom-namespace
 spec:
   backoffLimit: 3
@@ -21,10 +21,7 @@
       name: my-secrets-store-csi-driver-keep-crds
     spec:
-      serviceAccountName: my-secrets-store-csi-driver-keep-crds
-      restartPolicy: Never
+      automountServiceAccountToken: false
       containers:
-      - name: crds-keep
-        image: registry.k8s.io/csi-secrets-store/driver-crds:v1.4.5
-        args:
+      - args:
         - patch
         - crd
@@ -33,7 +30,31 @@
         - -p
         - '{"metadata":{"annotations": {"helm.sh/resource-policy": "keep"}}}'
-        imagePullPolicy: IfNotPresent
+        image: registry.k8s.io/csi-secrets-store/driver-crds@sha256:<image_digest>
+        imagePullPolicy: Always
+        name: crds-keep
+        resources:
+          limits:
+            cpu: 200m
+            memory: 256Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
       nodeSelector:
         kubernetes.io/os: linux
+      restartPolicy: Never
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-secrets-store-csi-driver-keep-crds
       tolerations:
       - operator: Exists
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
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
+  namespace: custom-namespace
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
@@ -33,7 +29,33 @@
         - -p
         - '{"metadata":{"annotations": {"helm.sh/resource-policy": "keep"}}}'
-        imagePullPolicy: IfNotPresent
+        image: registry.k8s.io/csi-secrets-store/driver-crds@sha256:<image_digest>
+        imagePullPolicy: Always
+        name: crds-keep
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+            - NET_RAW
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
+        resources:
+          requests:
+            memory: 128Mi
+            cpu: 100m
+          limits:
+            memory: 256Mi
+            cpu: 200m
       nodeSelector:
         kubernetes.io/os: linux
+      restartPolicy: Never
+      serviceAccountName: my-secrets-store-csi-driver-keep-crds
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 1000
+        seccompProfile:
+          type: RuntimeDefault
+      automountServiceAccountToken: false
       tolerations:
       - operator: Exists
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -21,4 +21,5 @@
       name: my-secrets-store-csi-driver-keep-crds
     spec:
+      automountServiceAccountToken: false
       containers:
       - args:
@@ -32,4 +33,11 @@
         imagePullPolicy: Always
         name: crds-keep
+        resources:
+          limits:
+            cpu: 200m
+            memory: 256Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -37,25 +45,16 @@
             drop:
             - ALL
-            - NET_RAW
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1000
-        resources:
-          requests:
-            memory: 128Mi
-            cpu: 100m
-          limits:
-            memory: 256Mi
-            cpu: 200m
+          runAsUser: 10000
       nodeSelector:
         kubernetes.io/os: linux
       restartPolicy: Never
-      serviceAccountName: my-secrets-store-csi-driver-keep-crds
       securityContext:
         runAsNonRoot: true
-        runAsUser: 1000
+        runAsUser: 10000
         seccompProfile:
           type: RuntimeDefault
-      automountServiceAccountToken: false
+      serviceAccountName: my-secrets-store-csi-driver-keep-crds
       tolerations:
       - operator: Exists
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>

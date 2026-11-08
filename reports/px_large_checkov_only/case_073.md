# case_073 · Job `my-hpe-csi-driver-pre-install`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 changed outside security settings: $.spec.template.metadata.name<br>P1 container command/args changed: $.spec.template.spec.containers[0].args[0]<br>P1 container image changed: $.spec.template.spec.containers[0].image |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 18 | checkov 18 | False |
| 1 | 1 | checkov 1 | True |
| 2 | 1 | checkov 1 | True |
| 3 | 1 | checkov 1 | False |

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
@@ -2,30 +2,46 @@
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
+      automountServiceAccountToken: false
       containers:
-      - name: pre-install
-        image: quay.io/hpestorage/csi-driver:v2.5.0
-        imagePullPolicy: IfNotPresent
+      - args:
+        - echo "Validating Secret..."; echo "Validation successful."
         command:
         - /bin/sh
         - -c
-        args:
-        - 'echo "Validating Secret..."
-
-
-          echo "Validation successful."
-
-          '
+        image: quay.io/hpestorage/csi-driver@sha256:<image_digest>
+        imagePullPolicy: Always
+        name: pre-install
+        resources:
+          limits:
+            cpu: 500m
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
+      restartPolicy: Never
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,30 +2,48 @@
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
+      automountServiceAccountToken: false
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       containers:
-      - name: pre-install
-        image: quay.io/hpestorage/csi-driver:v2.5.0
-        imagePullPolicy: IfNotPresent
+      - args:
+        - 'echo "Validating Secret..."
+
+          echo "Validation successful." '
         command:
         - /bin/sh
         - -c
-        args:
-        - 'echo "Validating Secret..."
-
-
-          echo "Validation successful."
-
-          '
+        image: quay.io/hpestorage/csi-driver@sha256:<image_digest>
+        imagePullPolicy: Always
+        name: pre-install
+        resources:
+          requests:
+            cpu: 100m
+            memory: 128Mi
+          limits:
+            cpu: 500m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+      restartPolicy: Never
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -16,14 +16,7 @@
     spec:
       automountServiceAccountToken: false
-      securityContext:
-        runAsNonRoot: true
-        runAsUser: 10000
-        seccompProfile:
-          type: RuntimeDefault
       containers:
       - args:
-        - 'echo "Validating Secret..."
-
-          echo "Validation successful." '
+        - echo "Validating Secret..."; echo "Validation successful."
         command:
         - /bin/sh
@@ -33,10 +26,10 @@
         name: pre-install
         resources:
+          limits:
+            cpu: 500m
+            memory: 256Mi
           requests:
             cpu: 100m
             memory: 128Mi
-          limits:
-            cpu: 500m
-            memory: 256Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -48,2 +41,7 @@
           runAsUser: 10000
       restartPolicy: Never
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>

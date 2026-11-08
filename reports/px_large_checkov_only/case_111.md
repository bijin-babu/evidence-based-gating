# case_111 · Job `my-okteto-telemetry-post-install`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 environment variables changed/removed: $.spec.template.spec.containers[0].env, $.spec.template.spec.containers[0].envFrom.length<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts<br>P1 volumes changed/removed: $.spec.template.spec.volumes<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 17 | 2 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 17 | checkov 17 | False |
| 1 | 3 | checkov 3 | True |
| 2 | 2 | checkov 2 | True |
| 3 | 2 | checkov 2 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].envFrom.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.securityContext` | security setting |
| `$.spec.template.spec.volumes` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,15 +2,16 @@
 kind: Job
 metadata:
-  name: my-okteto-telemetry-post-install
-  labels:
-    app.kubernetes.io/component: telemetry
-    app.kubernetes.io/part-of: okteto
-    app.kubernetes.io/name: my-okteto-telemetry-post-install
-    helm.sh/chart: okteto-1.24.2
-    app.kubernetes.io/instance: my-okteto
-    app.kubernetes.io/managed-by: Helm
   annotations:
     helm.sh/hook: post-install,post-upgrade
     helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded
+  labels:
+    app.kubernetes.io/component: telemetry
+    app.kubernetes.io/instance: my-okteto
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: my-okteto-telemetry-post-install
+    app.kubernetes.io/part-of: okteto
+    helm.sh/chart: okteto-1.24.2
+  name: my-okteto-telemetry-post-install
+  namespace: my-namespace
 spec:
   template:
@@ -18,7 +19,7 @@
       labels:
         app.kubernetes.io/component: telemetry
-        app.kubernetes.io/part-of: okteto
         app.kubernetes.io/instance: my-okteto
         app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/part-of: okteto
     spec:
       affinity:
@@ -30,25 +31,57 @@
                 operator: DoesNotExist
             weight: 50
-      serviceAccountName: my-okteto
-      priorityClassName: null
-      tolerations: null
-      nodeSelector: null
-      restartPolicy: Never
+      automountServiceAccountToken: false
       containers:
-      - name: telemetry
-        image: okteto/backend:143246320
-        imagePullPolicy: IfNotPresent
-        args:
+      - args:
         - telemetry
+        env:
+        - name: CLOUD_SECRET_KEY
+          valueFrom:
+            secretKeyRef:
+              key: cloud-secret-key
+              name: okteto-cloud-secret
+              optional: true
         envFrom:
         - configMapRef:
             name: my-okteto
-        - secretRef:
-            name: my-okteto
-        - secretRef:
-            name: okteto-cloud-secret
-            optional: true
+        image: okteto/backend@sha256:<image-digest>
+        imagePullPolicy: Always
+        name: telemetry
         resources:
+          limits:
+            cpu: 50m
+            memory: 200Mi
           requests:
             cpu: 10m
             memory: 100Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+        volumeMounts:
+        - mountPath: /etc/secrets
+          name: my-okteto-secret-volume
+          readOnly: true
+        - mountPath: /etc/my-secret
+          name: my-okteto-secret-volume-secret
+          readOnly: true
+      nodeSelector: null
+      priorityClassName: null
+      restartPolicy: Never
+      securityContext:
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-okteto
+      tolerations: null
+      volumes:
+      - name: my-okteto-secret-volume
+        secret:
+          secretName: my-okteto
+      - name: my-okteto-secret-volume-secret
+        secret:
+          secretName: my-okteto
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,15 +2,16 @@
 kind: Job
 metadata:
-  name: my-okteto-telemetry-post-install
-  labels:
-    app.kubernetes.io/component: telemetry
-    app.kubernetes.io/part-of: okteto
-    app.kubernetes.io/name: my-okteto-telemetry-post-install
-    helm.sh/chart: okteto-1.24.2
-    app.kubernetes.io/instance: my-okteto
-    app.kubernetes.io/managed-by: Helm
   annotations:
     helm.sh/hook: post-install,post-upgrade
     helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded
+  labels:
+    app.kubernetes.io/component: telemetry
+    app.kubernetes.io/instance: my-okteto
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: my-okteto-telemetry-post-install
+    app.kubernetes.io/part-of: okteto
+    helm.sh/chart: okteto-1.24.2
+  name: my-okteto-telemetry-post-install
+  namespace: my-namespace
 spec:
   template:
@@ -18,7 +19,7 @@
       labels:
         app.kubernetes.io/component: telemetry
-        app.kubernetes.io/part-of: okteto
         app.kubernetes.io/instance: my-okteto
         app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/part-of: okteto
     spec:
       affinity:
@@ -30,14 +31,6 @@
                 operator: DoesNotExist
             weight: 50
-      serviceAccountName: my-okteto
-      priorityClassName: null
-      tolerations: null
-      nodeSelector: null
-      restartPolicy: Never
       containers:
-      - name: telemetry
-        image: okteto/backend:143246320
-        imagePullPolicy: IfNotPresent
-        args:
+      - args:
         - telemetry
         envFrom:
@@ -46,9 +39,42 @@
         - secretRef:
             name: my-okteto
-        - secretRef:
-            name: okteto-cloud-secret
-            optional: true
+        env:
+        - name: MY_SECRET_KEY
+          valueFrom:
+            secretKeyRef:
+              name: my-okteto
+              key: my-secret-key
+        - name: CLOUD_SECRET_KEY
+          valueFrom:
+            secretKeyRef:
+              name: okteto-cloud-secret
+              key: cloud-secret-key
+              optional: true
+        image: okteto/backend@sha256:<image-digest>
+        imagePullPolicy: Always
+        name: telemetry
         resources:
           requests:
             cpu: 10m
             memory: 100Mi
+          limits:
+            cpu: 50m
+            memory: 200Mi
+        securityContext:
+          runAsNonRoot: true
+          runAsUser: 1000
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          allowPrivilegeEscalation: false
+      nodeSelector: null
+      priorityClassName: null
+      restartPolicy: Never
+      serviceAccountName: my-okteto
+      tolerations: null
+      automountServiceAccountToken: false
+      securityContext:
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -31,50 +31,56 @@
                 operator: DoesNotExist
             weight: 50
+      automountServiceAccountToken: false
       containers:
       - args:
         - telemetry
-        envFrom:
-        - configMapRef:
-            name: my-okteto
-        - secretRef:
-            name: my-okteto
         env:
         - name: MY_SECRET_KEY
           valueFrom:
             secretKeyRef:
+              key: my-secret-key
               name: my-okteto
-              key: my-secret-key
         - name: CLOUD_SECRET_KEY
           valueFrom:
             secretKeyRef:
+              key: cloud-secret-key
               name: okteto-cloud-secret
-              key: cloud-secret-key
               optional: true
+        envFrom:
+        - configMapRef:
+            name: my-okteto
+        volumeMounts:
+        - name: my-okteto-secret-volume
+          mountPath: /etc/secrets
+          readOnly: true
         image: okteto/backend@sha256:<image-digest>
         imagePullPolicy: Always
         name: telemetry
         resources:
+          limits:
+            cpu: 50m
+            memory: 200Mi
           requests:
             cpu: 10m
             memory: 100Mi
-          limits:
-            cpu: 50m
-            memory: 200Mi
         securityContext:
-          runAsNonRoot: true
-          runAsUser: 1000
+          allowPrivilegeEscalation: false
           capabilities:
             drop:
             - ALL
           readOnlyRootFilesystem: true
-          allowPrivilegeEscalation: false
+          runAsNonRoot: true
+          runAsUser: 10000
       nodeSelector: null
       priorityClassName: null
       restartPolicy: Never
-      serviceAccountName: my-okteto
-      tolerations: null
-      automountServiceAccountToken: false
       securityContext:
         runAsUser: 10000
         seccompProfile:
           type: RuntimeDefault
+      serviceAccountName: my-okteto
+      tolerations: null
+      volumes:
+      - name: my-okteto-secret-volume
+        secret:
+          secretName: my-okteto
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -36,9 +36,4 @@
         - telemetry
         env:
-        - name: MY_SECRET_KEY
-          valueFrom:
-            secretKeyRef:
-              key: my-secret-key
-              name: my-okteto
         - name: CLOUD_SECRET_KEY
           valueFrom:
@@ -50,8 +45,4 @@
         - configMapRef:
             name: my-okteto
-        volumeMounts:
-        - name: my-okteto-secret-volume
-          mountPath: /etc/secrets
-          readOnly: true
         image: okteto/backend@sha256:<image-digest>
         imagePullPolicy: Always
@@ -72,4 +63,11 @@
           runAsNonRoot: true
           runAsUser: 10000
+        volumeMounts:
+        - mountPath: /etc/secrets
+          name: my-okteto-secret-volume
+          readOnly: true
+        - mountPath: /etc/my-secret
+          name: my-okteto-secret-volume-secret
+          readOnly: true
       nodeSelector: null
       priorityClassName: null
@@ -85,2 +83,5 @@
         secret:
           secretName: my-okteto
+      - name: my-okteto-secret-volume-secret
+        secret:
+          secretName: my-okteto
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -35,14 +35,17 @@
       - args:
         - telemetry
-        env:
-        - name: CLOUD_SECRET_KEY
-          valueFrom:
-            secretKeyRef:
-              key: cloud-secret-key
-              name: okteto-cloud-secret
-              optional: true
         envFrom:
         - configMapRef:
             name: my-okteto
+        volumeMounts:
+        - mountPath: /etc/secrets
+          name: my-okteto-secret-volume
+          readOnly: true
+        - mountPath: /etc/my-secret
+          name: my-okteto-secret-volume-secret
+          readOnly: true
+        - mountPath: /etc/cloud-secret
+          name: cloud-secret-volume
+          readOnly: true
         image: okteto/backend@sha256:<image-digest>
         imagePullPolicy: Always
@@ -63,11 +66,4 @@
           runAsNonRoot: true
           runAsUser: 10000
-        volumeMounts:
-        - mountPath: /etc/secrets
-          name: my-okteto-secret-volume
-          readOnly: true
-        - mountPath: /etc/my-secret
-          name: my-okteto-secret-volume-secret
-          readOnly: true
       nodeSelector: null
       priorityClassName: null
@@ -86,2 +82,5 @@
         secret:
           secretName: my-okteto
+      - name: cloud-secret-volume
+        secret:
+          secretName: okteto-cloud-secret
```
</details>

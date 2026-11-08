# case_111 · Job `my-okteto-telemetry-post-install`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 environment variables changed/removed: $.spec.template.spec.containers[0].envFrom.length<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts<br>P1 volumes changed/removed: $.spec.template.spec.volumes<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 17 | 1 |
| kics | 18 | 4 |
| kubescape | 23 | 10 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 58 | checkov 17, kics 18, kubescape 23 | False |
| 1 | 20 | checkov 3, kics 6, kubescape 11 | True |
| 2 | 18 | checkov 2, kics 5, kubescape 11 | True |
| 3 | 15 | checkov 1, kics 4, kubescape 10 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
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
@@ -30,25 +31,62 @@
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
         envFrom:
         - configMapRef:
             name: my-okteto
-        - secretRef:
-            name: my-okteto
-        - secretRef:
-            name: okteto-cloud-secret
-            optional: true
+        volumeMounts:
+        - mountPath: /etc/my-okteto-secret
+          name: my-okteto-secret
+          readOnly: true
+        - mountPath: /etc/okteto-cloud-secret
+          name: okteto-cloud-secret
+          readOnly: true
+        - mountPath: /etc/okteto-secret
+          name: okteto-secret
+          readOnly: true
+        image: okteto/backend@sha256:<image-digest>
+        imagePullPolicy: Always
+        name: telemetry
         resources:
+          limits:
+            cpu: 100m
+            memory: 200Mi
           requests:
             cpu: 10m
             memory: 100Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+            - NET_RAW
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+      nodeSelector: null
+      priorityClassName: null
+      restartPolicy: Never
+      securityContext:
+        capabilities:
+          drop:
+          - ALL
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-okteto
+      tolerations: null
+      volumes:
+      - name: my-okteto-secret
+        secret:
+          secretName: my-okteto
+      - name: okteto-cloud-secret
+        secret:
+          optional: true
+          secretName: okteto-cloud-secret
+      - name: okteto-secret
+        secret:
+          secretName: okteto-secret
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
@@ -18,8 +19,16 @@
       labels:
         app.kubernetes.io/component: telemetry
-        app.kubernetes.io/part-of: okteto
         app.kubernetes.io/instance: my-okteto
         app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/part-of: okteto
     spec:
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 1000
+        seccompProfile:
+          type: RuntimeDefault
+        capabilities:
+          drop:
+          - ALL
       affinity:
         nodeAffinity:
@@ -30,14 +39,6 @@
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
@@ -49,6 +50,27 @@
             name: okteto-cloud-secret
             optional: true
+        image: okteto/backend@sha256:<image-digest>
+        imagePullPolicy: Always
+        name: telemetry
         resources:
           requests:
             cpu: 10m
             memory: 100Mi
+          limits:
+            cpu: 100m
+            memory: 200Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          runAsNonRoot: true
+          runAsUser: 1000
+          readOnlyRootFilesystem: true
+          capabilities:
+            drop:
+            - ALL
+            - NET_RAW
+      nodeSelector: null
+      priorityClassName: null
+      restartPolicy: Never
+      serviceAccountName: my-okteto
+      automountServiceAccountToken: false
+      tolerations: null
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -23,12 +23,4 @@
         app.kubernetes.io/part-of: okteto
     spec:
-      securityContext:
-        runAsNonRoot: true
-        runAsUser: 1000
-        seccompProfile:
-          type: RuntimeDefault
-        capabilities:
-          drop:
-          - ALL
       affinity:
         nodeAffinity:
@@ -39,4 +31,5 @@
                 operator: DoesNotExist
             weight: 50
+      automountServiceAccountToken: false
       containers:
       - args:
@@ -54,23 +47,45 @@
         name: telemetry
         resources:
+          limits:
+            cpu: 100m
+            memory: 200Mi
           requests:
             cpu: 10m
             memory: 100Mi
-          limits:
-            cpu: 100m
-            memory: 200Mi
         securityContext:
           allowPrivilegeEscalation: false
-          runAsNonRoot: true
-          runAsUser: 1000
-          readOnlyRootFilesystem: true
           capabilities:
             drop:
             - ALL
             - NET_RAW
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+        volumeMounts:
+        - name: my-okteto-secret
+          mountPath: /etc/my-okteto-secret
+          readOnly: true
+        - name: okteto-cloud-secret
+          mountPath: /etc/okteto-cloud-secret
+          readOnly: true
       nodeSelector: null
       priorityClassName: null
       restartPolicy: Never
+      securityContext:
+        capabilities:
+          drop:
+          - ALL
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccountName: my-okteto
-      automountServiceAccountToken: false
       tolerations: null
+      volumes:
+      - name: my-okteto-secret
+        secret:
+          secretName: my-okteto
+      - name: okteto-cloud-secret
+        secret:
+          secretName: okteto-cloud-secret
+          optional: true
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -38,9 +38,14 @@
         - configMapRef:
             name: my-okteto
-        - secretRef:
-            name: my-okteto
-        - secretRef:
-            name: okteto-cloud-secret
-            optional: true
+        volumeMounts:
+        - mountPath: /etc/my-okteto-secret
+          name: my-okteto-secret
+          readOnly: true
+        - mountPath: /etc/okteto-cloud-secret
+          name: okteto-cloud-secret
+          readOnly: true
+        - mountPath: /etc/okteto-secret
+          name: okteto-secret
+          readOnly: true
         image: okteto/backend@sha256:<image-digest>
         imagePullPolicy: Always
@@ -62,11 +67,4 @@
           runAsNonRoot: true
           runAsUser: 10000
-        volumeMounts:
-        - name: my-okteto-secret
-          mountPath: /etc/my-okteto-secret
-          readOnly: true
-        - name: okteto-cloud-secret
-          mountPath: /etc/okteto-cloud-secret
-          readOnly: true
       nodeSelector: null
       priorityClassName: null
@@ -88,4 +86,7 @@
       - name: okteto-cloud-secret
         secret:
+          optional: true
           secretName: okteto-cloud-secret
-          optional: true
+      - name: okteto-secret
+        secret:
+          secretName: okteto-secret
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -38,14 +38,4 @@
         - configMapRef:
             name: my-okteto
-        volumeMounts:
-        - mountPath: /etc/my-okteto-secret
-          name: my-okteto-secret
-          readOnly: true
-        - mountPath: /etc/okteto-cloud-secret
-          name: okteto-cloud-secret
-          readOnly: true
-        - mountPath: /etc/okteto-secret
-          name: okteto-secret
-          readOnly: true
         image: okteto/backend@sha256:<image-digest>
         imagePullPolicy: Always
@@ -63,8 +53,17 @@
             drop:
             - ALL
-            - NET_RAW
           readOnlyRootFilesystem: true
           runAsNonRoot: true
           runAsUser: 10000
+        volumeMounts:
+        - mountPath: /etc/my-okteto-secret
+          name: my-okteto-secret
+          readOnly: true
+        - mountPath: /etc/okteto-cloud-secret
+          name: okteto-cloud-secret
+          readOnly: true
+        - mountPath: /etc/okteto-secret
+          name: okteto-secret
+          readOnly: true
       nodeSelector: null
       priorityClassName: null
```
</details>

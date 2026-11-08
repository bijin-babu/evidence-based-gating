# case_051 · Deployment `my-nats-box`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 20 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 20 | checkov 20 | False |
| 1 | 4 | checkov 4 | True |
| 2 | 2 | checkov 2 | True |
| 3 | 1 | checkov 1 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations` | security setting |
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,4 +2,6 @@
 kind: Deployment
 metadata:
+  annotations:
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
   labels:
     app.kubernetes.io/component: nats-box
@@ -10,4 +12,5 @@
     helm.sh/chart: nats-1.2.4
   name: my-nats-box
+  namespace: my-namespace
 spec:
   replicas: 1
@@ -26,5 +29,8 @@
         app.kubernetes.io/version: 2.10.20
         helm.sh/chart: nats-1.2.4
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
+      automountServiceAccountToken: false
       containers:
       - args:
@@ -40,10 +46,45 @@
           cd \"$work_dir\"\nexec /entrypoint.sh \"$@\"\n"
         - --
-        image: natsio/nats-box:0.14.4
+        image: natsio/nats-box@sha256:<image_digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          exec:
+            command:
+            - cat
+            - /tmp/healthy
+          initialDelaySeconds: 10
+          periodSeconds: 10
         name: nats-box
+        readinessProbe:
+          exec:
+            command:
+            - cat
+            - /tmp/healthy
+          initialDelaySeconds: 5
+          periodSeconds: 5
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
+          seccompProfile:
+            type: RuntimeDefault
         volumeMounts:
         - mountPath: /etc/nats-contexts
           name: contexts
       enableServiceLinks: false
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
       volumes:
       - name: contexts
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -10,4 +10,5 @@
     helm.sh/chart: nats-1.2.4
   name: my-nats-box
+  namespace: my-namespace
 spec:
   replicas: 1
@@ -40,9 +41,38 @@
           cd \"$work_dir\"\nexec /entrypoint.sh \"$@\"\n"
         - --
-        image: natsio/nats-box:0.14.4
+        image: natsio/nats-box@sha256:<image_digest>
         name: nats-box
         volumeMounts:
         - mountPath: /etc/nats-contexts
           name: contexts
+        securityContext:
+          runAsNonRoot: true
+          runAsUser: 1000
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+        resources:
+          requests:
+            cpu: 100m
+            memory: 128Mi
+          limits:
+            cpu: 500m
+            memory: 256Mi
+        readinessProbe:
+          exec:
+            command:
+            - cat
+            - /tmp/healthy
+          initialDelaySeconds: 5
+          periodSeconds: 5
+        livenessProbe:
+          exec:
+            command:
+            - cat
+            - /tmp/healthy
+          initialDelaySeconds: 10
+          periodSeconds: 10
+        imagePullPolicy: Always
       enableServiceLinks: false
       volumes:
@@ -50,2 +80,6 @@
         secret:
           secretName: my-nats-box-contexts
+      securityContext:
+        runAsUser: 1000
+        runAsNonRoot: true
+      automountServiceAccountToken: false
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -11,4 +11,6 @@
   name: my-nats-box
   namespace: my-namespace
+  annotations:
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
 spec:
   replicas: 1
@@ -28,4 +30,5 @@
         helm.sh/chart: nats-1.2.4
     spec:
+      automountServiceAccountToken: false
       containers:
       - args:
@@ -42,22 +45,13 @@
         - --
         image: natsio/nats-box@sha256:<image_digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          exec:
+            command:
+            - cat
+            - /tmp/healthy
+          initialDelaySeconds: 10
+          periodSeconds: 10
         name: nats-box
-        volumeMounts:
-        - mountPath: /etc/nats-contexts
-          name: contexts
-        securityContext:
-          runAsNonRoot: true
-          runAsUser: 1000
-          capabilities:
-            drop:
-            - ALL
-          readOnlyRootFilesystem: true
-        resources:
-          requests:
-            cpu: 100m
-            memory: 128Mi
-          limits:
-            cpu: 500m
-            memory: 256Mi
         readinessProbe:
           exec:
@@ -67,19 +61,28 @@
           initialDelaySeconds: 5
           periodSeconds: 5
-        livenessProbe:
-          exec:
-            command:
-            - cat
-            - /tmp/healthy
-          initialDelaySeconds: 10
-          periodSeconds: 10
-        imagePullPolicy: Always
+        resources:
+          limits:
+            cpu: 500m
+            memory: 256Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
+        securityContext:
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+          allowPrivilegeEscalation: false
+        volumeMounts:
+        - mountPath: /etc/nats-contexts
+          name: contexts
       enableServiceLinks: false
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
       volumes:
       - name: contexts
         secret:
           secretName: my-nats-box-contexts
-      securityContext:
-        runAsUser: 1000
-        runAsNonRoot: true
-      automountServiceAccountToken: false
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -2,4 +2,6 @@
 kind: Deployment
 metadata:
+  annotations:
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
   labels:
     app.kubernetes.io/component: nats-box
@@ -11,6 +13,4 @@
   name: my-nats-box
   namespace: my-namespace
-  annotations:
-    seccomp.security.alpha.kubernetes.io/pod: runtime/default
 spec:
   replicas: 1
@@ -29,4 +29,6 @@
         app.kubernetes.io/version: 2.10.20
         helm.sh/chart: nats-1.2.4
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       automountServiceAccountToken: false
@@ -69,4 +71,5 @@
             memory: 128Mi
         securityContext:
+          allowPrivilegeEscalation: false
           capabilities:
             drop:
@@ -75,5 +78,6 @@
           runAsNonRoot: true
           runAsUser: 10000
-          allowPrivilegeEscalation: false
+          seccompProfile:
+            type: RuntimeDefault
         volumeMounts:
         - mountPath: /etc/nats-contexts
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -22,4 +22,6 @@
   template:
     metadata:
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app.kubernetes.io/component: nats-box
@@ -29,6 +31,4 @@
         app.kubernetes.io/version: 2.10.20
         helm.sh/chart: nats-1.2.4
-      annotations:
-        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       automountServiceAccountToken: false
```
</details>

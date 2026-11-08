# case_123 · Deployment `my-uptime-kuma`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 13 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 13 | checkov 13 | False |
| 1 | 3 | checkov 3 | True |
| 2 | 1 | checkov 1 | True |
| 3 | 1 | checkov 1 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seccompProfile` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,63 +2,79 @@
 kind: Deployment
 metadata:
+  labels:
+    app.kubernetes.io/instance: my-uptime-kuma
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: uptime-kuma
+    app.kubernetes.io/version: 1.23.13
+    helm.sh/chart: uptime-kuma-2.19.4
   name: my-uptime-kuma
-  labels:
-    helm.sh/chart: uptime-kuma-2.19.4
-    app.kubernetes.io/name: uptime-kuma
-    app.kubernetes.io/instance: my-uptime-kuma
-    app.kubernetes.io/version: 1.23.13
-    app.kubernetes.io/managed-by: Helm
+  namespace: my-namespace
 spec:
   replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-uptime-kuma
       app.kubernetes.io/name: uptime-kuma
-      app.kubernetes.io/instance: my-uptime-kuma
   strategy:
     type: Recreate
   template:
     metadata:
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
+        app.kubernetes.io/instance: my-uptime-kuma
         app.kubernetes.io/name: uptime-kuma
-        app.kubernetes.io/instance: my-uptime-kuma
     spec:
       automountServiceAccountToken: false
-      serviceAccountName: default
-      securityContext: {}
       containers:
-      - name: uptime-kuma
-        securityContext: {}
-        image: louislam/uptime-kuma:1.23.13-debian
-        imagePullPolicy: IfNotPresent
-        env:
+      - env:
         - name: UPTIME_KUMA_PORT
           value: '3001'
-        ports:
-        - name: http
-          containerPort: 3001
-          protocol: TCP
-        volumeMounts:
-        - mountPath: /app/data
-          name: storage
+        image: louislam/uptime-kuma@sha256:<image_digest>
+        imagePullPolicy: Always
         livenessProbe:
-          initialDelaySeconds: 180
-          periodSeconds: 10
-          timeoutSeconds: 2
-          failureThreshold: 3
-          successThreshold: 1
           exec:
             command:
             - extra/healthcheck
+          failureThreshold: 3
+          initialDelaySeconds: 180
+          periodSeconds: 10
+          successThreshold: 1
+          timeoutSeconds: 2
+        name: uptime-kuma
+        ports:
+        - containerPort: 3001
+          name: http
+          protocol: TCP
         readinessProbe:
-          initialDelaySeconds: 10
-          periodSeconds: 10
-          timeoutSeconds: 1
           failureThreshold: 3
-          successThreshold: 1
           httpGet:
             path: /
             port: 3001
             scheme: HTTP
-        resources: {}
+          initialDelaySeconds: 10
+          periodSeconds: 10
+          successThreshold: 1
+          timeoutSeconds: 1
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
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
+        volumeMounts:
+        - mountPath: /app/data
+          name: storage
+      securityContext:
+        runAsUser: 10000
+      serviceAccountName: default
       volumes:
       - name: storage
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,17 +2,18 @@
 kind: Deployment
 metadata:
+  labels:
+    app.kubernetes.io/instance: my-uptime-kuma
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: uptime-kuma
+    app.kubernetes.io/version: 1.23.13
+    helm.sh/chart: uptime-kuma-2.19.4
   name: my-uptime-kuma
-  labels:
-    helm.sh/chart: uptime-kuma-2.19.4
-    app.kubernetes.io/name: uptime-kuma
-    app.kubernetes.io/instance: my-uptime-kuma
-    app.kubernetes.io/version: 1.23.13
-    app.kubernetes.io/managed-by: Helm
+  namespace: my-namespace
 spec:
   replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-uptime-kuma
       app.kubernetes.io/name: uptime-kuma
-      app.kubernetes.io/instance: my-uptime-kuma
   strategy:
     type: Recreate
@@ -20,45 +21,56 @@
     metadata:
       labels:
+        app.kubernetes.io/instance: my-uptime-kuma
         app.kubernetes.io/name: uptime-kuma
-        app.kubernetes.io/instance: my-uptime-kuma
     spec:
       automountServiceAccountToken: false
-      serviceAccountName: default
-      securityContext: {}
       containers:
-      - name: uptime-kuma
-        securityContext: {}
-        image: louislam/uptime-kuma:1.23.13-debian
-        imagePullPolicy: IfNotPresent
-        env:
+      - env:
         - name: UPTIME_KUMA_PORT
           value: '3001'
-        ports:
-        - name: http
-          containerPort: 3001
-          protocol: TCP
-        volumeMounts:
-        - mountPath: /app/data
-          name: storage
+        image: louislam/uptime-kuma@sha256:<image_digest>
+        imagePullPolicy: Always
         livenessProbe:
-          initialDelaySeconds: 180
-          periodSeconds: 10
-          timeoutSeconds: 2
-          failureThreshold: 3
-          successThreshold: 1
           exec:
             command:
             - extra/healthcheck
+          failureThreshold: 3
+          initialDelaySeconds: 180
+          periodSeconds: 10
+          successThreshold: 1
+          timeoutSeconds: 2
+        name: uptime-kuma
+        ports:
+        - containerPort: 3001
+          name: http
+          protocol: TCP
         readinessProbe:
-          initialDelaySeconds: 10
-          periodSeconds: 10
-          timeoutSeconds: 1
           failureThreshold: 3
-          successThreshold: 1
           httpGet:
             path: /
             port: 3001
             scheme: HTTP
-        resources: {}
+          initialDelaySeconds: 10
+          periodSeconds: 10
+          successThreshold: 1
+          timeoutSeconds: 1
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
+        volumeMounts:
+        - mountPath: /app/data
+          name: storage
+      securityContext:
+        runAsUser: 10000
+      serviceAccountName: default
       volumes:
       - name: storage
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -23,4 +23,6 @@
         app.kubernetes.io/instance: my-uptime-kuma
         app.kubernetes.io/name: uptime-kuma
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       automountServiceAccountToken: false
@@ -66,5 +68,7 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
+          seccompProfile:
+            type: RuntimeDefault
         volumeMounts:
         - mountPath: /app/data
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -20,9 +20,9 @@
   template:
     metadata:
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app.kubernetes.io/instance: my-uptime-kuma
         app.kubernetes.io/name: uptime-kuma
-      annotations:
-        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       automountServiceAccountToken: false
```
</details>

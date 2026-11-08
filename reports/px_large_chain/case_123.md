# case_123 · Deployment `my-uptime-kuma`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 changed outside security settings: $.spec.strategy.rollingUpdate, $.spec.strategy.type (+1 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 13 | 1 |
| kics | 17 | 4 |
| kubescape | 20 | 7 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 50 | checkov 13, kics 17, kubescape 20 | False |
| 1 | 12 | checkov 1, kics 4, kubescape 7 | True |
| 2 | 12 | checkov 1, kics 4, kubescape 7 | True |
| 3 | 12 | checkov 1, kics 4, kubescape 7 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations` | security setting |
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.strategy.rollingUpdate` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.strategy.type` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.hostIPC` | security setting |
| `$.spec.template.spec.hostNetwork` | security setting |
| `$.spec.template.spec.hostPID` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |
| `$.spec.template.spec.securityContext.sysctls` | security setting |
| `$.spec.template.spec.shareProcessNamespace` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,63 +2,93 @@
 kind: Deployment
 metadata:
+  annotations:
+    container.apparmor.security.beta.kubernetes.io/uptime-kuma: runtime/default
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
+  namespace: custom-namespace
 spec:
   replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-uptime-kuma
       app.kubernetes.io/name: uptime-kuma
-      app.kubernetes.io/instance: my-uptime-kuma
   strategy:
-    type: Recreate
+    rollingUpdate:
+      maxSurge: 1
+      maxUnavailable: 0
+    type: RollingUpdate
   template:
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
+        image: louislam/uptime-kuma@sha256:<IMAGE_DIGEST>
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
+          requests:
+            cpu: 100m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+        volumeMounts:
+        - mountPath: /app/data
+          name: storage
+      hostIPC: false
+      hostNetwork: false
+      hostPID: false
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+        sysctls:
+        - name: net.ipv4.ip_local_port_range
+          value: 1024 65535
+      serviceAccountName: default
+      shareProcessNamespace: false
       volumes:
       - name: storage
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,63 +2,82 @@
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
+  namespace: custom-namespace
 spec:
   replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-uptime-kuma
       app.kubernetes.io/name: uptime-kuma
-      app.kubernetes.io/instance: my-uptime-kuma
   strategy:
-    type: Recreate
+    type: RollingUpdate
+    rollingUpdate:
+      maxSurge: 1
+      maxUnavailable: 0
   template:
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
+        image: louislam/uptime-kuma@sha256:<IMAGE_DIGEST>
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
+          requests:
+            cpu: 100m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+        volumeMounts:
+        - mountPath: /app/data
+          name: storage
+      securityContext:
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: default
       volumes:
       - name: storage
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -17,8 +17,8 @@
       app.kubernetes.io/name: uptime-kuma
   strategy:
-    type: RollingUpdate
     rollingUpdate:
       maxSurge: 1
       maxUnavailable: 0
+    type: RollingUpdate
   template:
     metadata:
@@ -76,8 +76,17 @@
         - mountPath: /app/data
           name: storage
+      hostIPC: false
+      hostNetwork: false
+      hostPID: false
       securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
         seccompProfile:
           type: RuntimeDefault
+        sysctls:
+        - name: net.ipv4.ip_local_port_range
+          value: 1024 65535
       serviceAccountName: default
+      shareProcessNamespace: false
       volumes:
       - name: storage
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
+    container.apparmor.security.beta.kubernetes.io/uptime-kuma: runtime/default
   labels:
     app.kubernetes.io/instance: my-uptime-kuma
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
(no change)
```
</details>

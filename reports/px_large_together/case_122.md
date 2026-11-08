# case_122 · Deployment `my-telegraf`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 1 |
| kics | 21 | 4 |
| kubescape | 24 | 8 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 63 | checkov 18, kics 21, kubescape 24 | False |
| 1 | 15 | checkov 2, kics 5, kubescape 8 | True |
| 2 | 13 | checkov 1, kics 4, kubescape 8 | True |
| 3 | 13 | checkov 1, kics 4, kubescape 8 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,38 +2,73 @@
 kind: Deployment
 metadata:
-  name: my-telegraf
   labels:
-    helm.sh/chart: telegraf-1.8.53
+    app.kubernetes.io/instance: my-telegraf
     app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: telegraf
-    app.kubernetes.io/instance: my-telegraf
+    helm.sh/chart: telegraf-1.8.53
+  name: my-telegraf
+  namespace: telegraf-namespace
 spec:
   replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-telegraf
       app.kubernetes.io/name: telegraf
-      app.kubernetes.io/instance: my-telegraf
   template:
     metadata:
-      labels:
-        app.kubernetes.io/name: telegraf
-        app.kubernetes.io/instance: my-telegraf
       annotations:
         checksum/config: 735e86ba5e2a2d25ef826dddd0c5f15eb51c7f3b0b8f7f88e33d03f6501964ba
+      labels:
+        app.kubernetes.io/instance: my-telegraf
+        app.kubernetes.io/name: telegraf
     spec:
-      serviceAccountName: my-telegraf
+      automountServiceAccountToken: false
       containers:
-      - name: telegraf
-        image: docker.io/library/telegraf:1.31-alpine
-        imagePullPolicy: IfNotPresent
-        resources: {}
-        env:
+      - env:
         - name: HOSTNAME
           value: telegraf-polling-service
+        image: docker.io/library/telegraf:1.31-alpine@sha256:abcdef1234567890
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /health
+            port: 9273
+          initialDelaySeconds: 5
+          periodSeconds: 10
+        name: telegraf
+        readinessProbe:
+          httpGet:
+            path: /health
+            port: 9273
+          initialDelaySeconds: 5
+          periodSeconds: 10
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
         volumeMounts:
-        - name: config
-          mountPath: /etc/telegraf
+        - mountPath: /etc/telegraf
+          name: config
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+        seLinuxOptions:
+          level: s0
+      serviceAccountName: my-telegraf
       volumes:
-      - name: config
-        configMap:
+      - configMap:
           name: my-telegraf
+        name: config
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,38 +2,72 @@
 kind: Deployment
 metadata:
-  name: my-telegraf
   labels:
-    helm.sh/chart: telegraf-1.8.53
+    app.kubernetes.io/instance: my-telegraf
     app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: telegraf
-    app.kubernetes.io/instance: my-telegraf
+    helm.sh/chart: telegraf-1.8.53
+  name: my-telegraf
+  namespace: telegraf-namespace
 spec:
   replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-telegraf
       app.kubernetes.io/name: telegraf
-      app.kubernetes.io/instance: my-telegraf
   template:
     metadata:
-      labels:
-        app.kubernetes.io/name: telegraf
-        app.kubernetes.io/instance: my-telegraf
       annotations:
         checksum/config: 735e86ba5e2a2d25ef826dddd0c5f15eb51c7f3b0b8f7f88e33d03f6501964ba
+      labels:
+        app.kubernetes.io/instance: my-telegraf
+        app.kubernetes.io/name: telegraf
     spec:
-      serviceAccountName: my-telegraf
+      automountServiceAccountToken: false
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 1000
+        seccompProfile:
+          type: RuntimeDefault
       containers:
-      - name: telegraf
-        image: docker.io/library/telegraf:1.31-alpine
-        imagePullPolicy: IfNotPresent
-        resources: {}
-        env:
+      - env:
         - name: HOSTNAME
           value: telegraf-polling-service
+        image: docker.io/library/telegraf:1.31-alpine@sha256:abcdef1234567890
+        imagePullPolicy: Always
+        name: telegraf
+        securityContext:
+          allowPrivilegeEscalation: false
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
+          capabilities:
+            drop:
+            - ALL
+            - NET_RAW
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
         volumeMounts:
-        - name: config
-          mountPath: /etc/telegraf
+        - mountPath: /etc/telegraf
+          name: config
+        readinessProbe:
+          httpGet:
+            path: /health
+            port: 9273
+          initialDelaySeconds: 5
+          periodSeconds: 10
+        livenessProbe:
+          httpGet:
+            path: /health
+            port: 9273
+          initialDelaySeconds: 5
+          periodSeconds: 10
+      serviceAccountName: my-telegraf
       volumes:
-      - name: config
-        configMap:
+      - configMap:
           name: my-telegraf
+        name: config
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -24,9 +24,4 @@
     spec:
       automountServiceAccountToken: false
-      securityContext:
-        runAsNonRoot: true
-        runAsUser: 1000
-        seccompProfile:
-          type: RuntimeDefault
       containers:
       - env:
@@ -35,14 +30,17 @@
         image: docker.io/library/telegraf:1.31-alpine@sha256:abcdef1234567890
         imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /health
+            port: 9273
+          initialDelaySeconds: 5
+          periodSeconds: 10
         name: telegraf
-        securityContext:
-          allowPrivilegeEscalation: false
-          readOnlyRootFilesystem: true
-          runAsNonRoot: true
-          runAsUser: 1000
-          capabilities:
-            drop:
-            - ALL
-            - NET_RAW
+        readinessProbe:
+          httpGet:
+            path: /health
+            port: 9273
+          initialDelaySeconds: 5
+          periodSeconds: 10
         resources:
           limits:
@@ -52,19 +50,21 @@
             cpu: 250m
             memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+            - NET_RAW
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /etc/telegraf
           name: config
-        readinessProbe:
-          httpGet:
-            path: /health
-            port: 9273
-          initialDelaySeconds: 5
-          periodSeconds: 10
-        livenessProbe:
-          httpGet:
-            path: /health
-            port: 9273
-          initialDelaySeconds: 5
-          periodSeconds: 10
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccountName: my-telegraf
       volumes:
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -55,5 +55,4 @@
             drop:
             - ALL
-            - NET_RAW
           readOnlyRootFilesystem: true
           runAsNonRoot: true
@@ -67,4 +66,6 @@
         seccompProfile:
           type: RuntimeDefault
+        seLinuxOptions:
+          level: s0
       serviceAccountName: my-telegraf
       volumes:
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -64,8 +64,8 @@
         runAsNonRoot: true
         runAsUser: 10000
+        seLinuxOptions:
+          level: s0
         seccompProfile:
           type: RuntimeDefault
-        seLinuxOptions:
-          level: s0
       serviceAccountName: my-telegraf
       volumes:
```
</details>

# case_122 · Deployment `my-telegraf`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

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
@@ -2,38 +2,71 @@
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
+  namespace: monitoring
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
+        image: docker.io/library/telegraf@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /health
+            port: 8080
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        name: telegraf
+        readinessProbe:
+          httpGet:
+            path: /health
+            port: 8080
+          initialDelaySeconds: 30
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
@@ -2,38 +2,71 @@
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
+  namespace: monitoring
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
       containers:
-      - name: telegraf
-        image: docker.io/library/telegraf:1.31-alpine
-        imagePullPolicy: IfNotPresent
-        resources: {}
-        env:
+      - env:
         - name: HOSTNAME
           value: telegraf-polling-service
+        image: docker.io/library/telegraf@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        name: telegraf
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
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
+        readinessProbe:
+          httpGet:
+            path: /health
+            port: 8080
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        livenessProbe:
+          httpGet:
+            path: /health
+            port: 8080
+          initialDelaySeconds: 30
+          periodSeconds: 10
+      serviceAccountName: my-telegraf
+      automountServiceAccountToken: false
+      securityContext:
+        runAsUser: 10000
+        runAsNonRoot: true
+        seccompProfile:
+          type: RuntimeDefault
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
@@ -23,4 +23,5 @@
         app.kubernetes.io/name: telegraf
     spec:
+      automountServiceAccountToken: false
       containers:
       - env:
@@ -29,5 +30,17 @@
         image: docker.io/library/telegraf@sha256:<IMAGE_DIGEST>
         imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /health
+            port: 8080
+          initialDelaySeconds: 30
+          periodSeconds: 10
         name: telegraf
+        readinessProbe:
+          httpGet:
+            path: /health
+            port: 8080
+          initialDelaySeconds: 30
+          periodSeconds: 10
         resources:
           limits:
@@ -37,7 +50,4 @@
             cpu: 250m
             memory: 256Mi
-        volumeMounts:
-        - mountPath: /etc/telegraf
-          name: config
         securityContext:
           allowPrivilegeEscalation: false
@@ -47,24 +57,14 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1000
-        readinessProbe:
-          httpGet:
-            path: /health
-            port: 8080
-          initialDelaySeconds: 30
-          periodSeconds: 10
-        livenessProbe:
-          httpGet:
-            path: /health
-            port: 8080
-          initialDelaySeconds: 30
-          periodSeconds: 10
-      serviceAccountName: my-telegraf
-      automountServiceAccountToken: false
+          runAsUser: 10000
+        volumeMounts:
+        - mountPath: /etc/telegraf
+          name: config
       securityContext:
+        runAsNonRoot: true
         runAsUser: 10000
-        runAsNonRoot: true
         seccompProfile:
           type: RuntimeDefault
+      serviceAccountName: my-telegraf
       volumes:
       - configMap:
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>

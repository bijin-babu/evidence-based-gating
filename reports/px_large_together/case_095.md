# case_095 · Deployment `my-locust-worker`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 16 | 1 |
| kics | 21 | 5 |
| kubescape | 24 | 8 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 61 | checkov 16, kics 21, kubescape 24 | False |
| 1 | 16 | checkov 2, kics 6, kubescape 8 | True |
| 2 | 14 | checkov 1, kics 5, kubescape 8 | True |
| 3 | 14 | checkov 1, kics 5, kubescape 8 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,21 +2,22 @@
 kind: Deployment
 metadata:
-  name: my-locust-worker
   labels:
+    app.kubernetes.io/instance: my-locust
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: locust
+    app.kubernetes.io/version: 2.15.1
     component: worker
     helm.sh/chart: locust-0.31.6
-    app.kubernetes.io/name: locust
-    app.kubernetes.io/instance: my-locust
     load_test: example
-    app.kubernetes.io/version: 2.15.1
-    app.kubernetes.io/managed-by: Helm
+  name: my-locust-worker
+  namespace: my-namespace
 spec:
+  replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-locust
+      app.kubernetes.io/name: locust
       component: worker
-      app.kubernetes.io/name: locust
-      app.kubernetes.io/instance: my-locust
       load_test: example
-  replicas: 1
   strategy:
     type: RollingUpdate
@@ -24,37 +25,24 @@
     metadata:
       annotations:
+        checksum/config-config: 9d213bb0f0810eb6cb5153e2ed0d5a04f7b9669eac2dbcf79cd26b78d8bdd627
         checksum/config-locust-lib: 51746b060b089e5cb03c95586e69483f25352423fa9d290e0c07d9b3d725bba7
         checksum/config-locust-locustfile: 8c0899dd49769eb8811f7dd45b2fbd7a2a31d0c28a033bab1c3ae563b2cb56cc
-        checksum/config-config: 9d213bb0f0810eb6cb5153e2ed0d5a04f7b9669eac2dbcf79cd26b78d8bdd627
         checksum/config-secret: 01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b
       labels:
+        app.kubernetes.io/instance: my-locust
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: locust
+        app.kubernetes.io/version: 2.15.1
         component: worker
         helm.sh/chart: locust-0.31.6
-        app.kubernetes.io/name: locust
-        app.kubernetes.io/instance: my-locust
         load_test: example
-        app.kubernetes.io/version: 2.15.1
-        app.kubernetes.io/managed-by: Helm
     spec:
-      securityContext: {}
-      serviceAccountName: my-locust-worker
+      automountServiceAccountToken: false
       containers:
-      - name: locust
-        securityContext: {}
-        image: locustio/locust:2.15.1
+      - args:
+        - --worker
         command:
         - sh
         - /config/docker-entrypoint.sh
-        args:
-        - --worker
-        imagePullPolicy: IfNotPresent
-        resources: {}
-        volumeMounts:
-        - name: locustfile
-          mountPath: /mnt/locust
-        - name: lib
-          mountPath: /mnt/locust/lib
-        - name: config
-          mountPath: /config
         env:
         - name: LOCUST_HOST
@@ -68,13 +56,56 @@
         - name: LOCUST_LOCUSTFILE
           value: /mnt/locust/main.py
+        image: locustio/locust@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /
+            port: 8089
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        name: locust
+        readinessProbe:
+          httpGet:
+            path: /
+            port: 8089
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 200m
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
+        - mountPath: /mnt/locust
+          name: locustfile
+        - mountPath: /mnt/locust/lib
+          name: lib
+        - mountPath: /config
+          name: config
       restartPolicy: Always
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-locust-worker
       volumes:
-      - name: lib
-        configMap:
+      - configMap:
           name: example-lib
-      - name: locustfile
-        configMap:
+        name: lib
+      - configMap:
           name: example-locustfile
-      - name: config
-        configMap:
+        name: locustfile
+      - configMap:
           name: my-locust-config
+        name: config
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,21 +2,22 @@
 kind: Deployment
 metadata:
-  name: my-locust-worker
   labels:
+    app.kubernetes.io/instance: my-locust
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: locust
+    app.kubernetes.io/version: 2.15.1
     component: worker
     helm.sh/chart: locust-0.31.6
-    app.kubernetes.io/name: locust
-    app.kubernetes.io/instance: my-locust
     load_test: example
-    app.kubernetes.io/version: 2.15.1
-    app.kubernetes.io/managed-by: Helm
+  name: my-locust-worker
+  namespace: my-namespace
 spec:
+  replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-locust
+      app.kubernetes.io/name: locust
       component: worker
-      app.kubernetes.io/name: locust
-      app.kubernetes.io/instance: my-locust
       load_test: example
-  replicas: 1
   strategy:
     type: RollingUpdate
@@ -24,37 +25,23 @@
     metadata:
       annotations:
+        checksum/config-config: 9d213bb0f0810eb6cb5153e2ed0d5a04f7b9669eac2dbcf79cd26b78d8bdd627
         checksum/config-locust-lib: 51746b060b089e5cb03c95586e69483f25352423fa9d290e0c07d9b3d725bba7
         checksum/config-locust-locustfile: 8c0899dd49769eb8811f7dd45b2fbd7a2a31d0c28a033bab1c3ae563b2cb56cc
-        checksum/config-config: 9d213bb0f0810eb6cb5153e2ed0d5a04f7b9669eac2dbcf79cd26b78d8bdd627
         checksum/config-secret: 01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b
       labels:
+        app.kubernetes.io/instance: my-locust
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: locust
+        app.kubernetes.io/version: 2.15.1
         component: worker
         helm.sh/chart: locust-0.31.6
-        app.kubernetes.io/name: locust
-        app.kubernetes.io/instance: my-locust
         load_test: example
-        app.kubernetes.io/version: 2.15.1
-        app.kubernetes.io/managed-by: Helm
     spec:
-      securityContext: {}
-      serviceAccountName: my-locust-worker
       containers:
-      - name: locust
-        securityContext: {}
-        image: locustio/locust:2.15.1
+      - args:
+        - --worker
         command:
         - sh
         - /config/docker-entrypoint.sh
-        args:
-        - --worker
-        imagePullPolicy: IfNotPresent
-        resources: {}
-        volumeMounts:
-        - name: locustfile
-          mountPath: /mnt/locust
-        - name: lib
-          mountPath: /mnt/locust/lib
-        - name: config
-          mountPath: /config
         env:
         - name: LOCUST_HOST
@@ -68,13 +55,58 @@
         - name: LOCUST_LOCUSTFILE
           value: /mnt/locust/main.py
+        image: locustio/locust@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        name: locust
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 200m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          runAsNonRoot: true
+          runAsUser: 1000
+          readOnlyRootFilesystem: true
+          capabilities:
+            drop:
+            - ALL
+            - NET_RAW
+        volumeMounts:
+        - mountPath: /mnt/locust
+          name: locustfile
+        - mountPath: /mnt/locust/lib
+          name: lib
+        - mountPath: /config
+          name: config
+        livenessProbe:
+          httpGet:
+            path: /
+            port: 8089
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        readinessProbe:
+          httpGet:
+            path: /
+            port: 8089
+          initialDelaySeconds: 30
+          periodSeconds: 10
       restartPolicy: Always
+      securityContext:
+        runAsUser: 1000
+        runAsNonRoot: true
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-locust-worker
+      automountServiceAccountToken: false
       volumes:
-      - name: lib
-        configMap:
+      - configMap:
           name: example-lib
-      - name: locustfile
-        configMap:
+        name: lib
+      - configMap:
           name: example-locustfile
-      - name: config
-        configMap:
+        name: locustfile
+      - configMap:
           name: my-locust-config
+        name: config
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -38,4 +38,5 @@
         load_test: example
     spec:
+      automountServiceAccountToken: false
       containers:
       - args:
@@ -57,5 +58,17 @@
         image: locustio/locust@sha256:<IMAGE_DIGEST>
         imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /
+            port: 8089
+          initialDelaySeconds: 30
+          periodSeconds: 10
         name: locust
+        readinessProbe:
+          httpGet:
+            path: /
+            port: 8089
+          initialDelaySeconds: 30
+          periodSeconds: 10
         resources:
           limits:
@@ -67,11 +80,10 @@
         securityContext:
           allowPrivilegeEscalation: false
-          runAsNonRoot: true
-          runAsUser: 1000
-          readOnlyRootFilesystem: true
           capabilities:
             drop:
             - ALL
-            - NET_RAW
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /mnt/locust
@@ -81,24 +93,11 @@
         - mountPath: /config
           name: config
-        livenessProbe:
-          httpGet:
-            path: /
-            port: 8089
-          initialDelaySeconds: 30
-          periodSeconds: 10
-        readinessProbe:
-          httpGet:
-            path: /
-            port: 8089
-          initialDelaySeconds: 30
-          periodSeconds: 10
       restartPolicy: Always
       securityContext:
-        runAsUser: 1000
         runAsNonRoot: true
+        runAsUser: 10000
         seccompProfile:
           type: RuntimeDefault
       serviceAccountName: my-locust-worker
-      automountServiceAccountToken: false
       volumes:
       - configMap:
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>

# case_095 · Deployment `my-locust-worker`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 16 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 16 | checkov 16 | False |
| 1 | 2 | checkov 2 | True |
| 2 | 1 | checkov 1 | True |
| 3 | 1 | checkov 1 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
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
+  namespace: custom-namespace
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
@@ -24,37 +25,25 @@
     metadata:
       annotations:
+        checksum/config-config: 9d213bb0f0810eb6cb5153e2ed0d5a04f7b9669eac2dbcf79cd26b78d8bdd627
         checksum/config-locust-lib: 51746b060b089e5cb03c95586e69483f25352423fa9d290e0c07d9b3d725bba7
         checksum/config-locust-locustfile: 8c0899dd49769eb8811f7dd45b2fbd7a2a31d0c28a033bab1c3ae563b2cb56cc
-        checksum/config-config: 9d213bb0f0810eb6cb5153e2ed0d5a04f7b9669eac2dbcf79cd26b78d8bdd627
         checksum/config-secret: 01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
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
@@ -68,13 +57,53 @@
         - name: LOCUST_LOCUSTFILE
           value: /mnt/locust/main.py
+        image: locustio/locust@sha256:<image-digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        name: locust
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 30
+          periodSeconds: 10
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
+          runAsUser: 10001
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
+        runAsUser: 10001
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
+  namespace: custom-namespace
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
@@ -24,37 +25,25 @@
     metadata:
       annotations:
+        checksum/config-config: 9d213bb0f0810eb6cb5153e2ed0d5a04f7b9669eac2dbcf79cd26b78d8bdd627
         checksum/config-locust-lib: 51746b060b089e5cb03c95586e69483f25352423fa9d290e0c07d9b3d725bba7
         checksum/config-locust-locustfile: 8c0899dd49769eb8811f7dd45b2fbd7a2a31d0c28a033bab1c3ae563b2cb56cc
-        checksum/config-config: 9d213bb0f0810eb6cb5153e2ed0d5a04f7b9669eac2dbcf79cd26b78d8bdd627
         checksum/config-secret: 01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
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
@@ -68,13 +57,53 @@
         - name: LOCUST_LOCUSTFILE
           value: /mnt/locust/main.py
+        image: locustio/locust@sha256:<image-digest>
+        imagePullPolicy: Always
+        name: locust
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
+          runAsUser: 1001
+        volumeMounts:
+        - mountPath: /mnt/locust
+          name: locustfile
+        - mountPath: /mnt/locust/lib
+          name: lib
+        - mountPath: /config
+          name: config
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 30
+          periodSeconds: 10
       restartPolicy: Always
+      securityContext:
+        runAsUser: 1001
+        runAsNonRoot: true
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
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -59,5 +59,17 @@
         image: locustio/locust@sha256:<image-digest>
         imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 30
+          periodSeconds: 10
         name: locust
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 30
+          periodSeconds: 10
         resources:
           limits:
@@ -71,5 +83,5 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10001
         volumeMounts:
         - mountPath: /mnt/locust
@@ -79,20 +91,8 @@
         - mountPath: /config
           name: config
-        livenessProbe:
-          httpGet:
-            path: /healthz
-            port: 8080
-          initialDelaySeconds: 30
-          periodSeconds: 10
-        readinessProbe:
-          httpGet:
-            path: /healthz
-            port: 8080
-          initialDelaySeconds: 30
-          periodSeconds: 10
       restartPolicy: Always
       securityContext:
-        runAsUser: 1001
         runAsNonRoot: true
+        runAsUser: 10001
         seccompProfile:
           type: RuntimeDefault
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>

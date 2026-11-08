# case_093 · Deployment `my-locust-master`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 15 | 1 |
| kics | 20 | 6 |
| kubescape | 23 | 10 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 58 | checkov 15, kics 20, kubescape 23 | False |
| 1 | 19 | checkov 2, kics 7, kubescape 10 | True |
| 2 | 17 | checkov 1, kics 6, kubescape 10 | True |
| 3 | 17 | checkov 1, kics 6, kubescape 10 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,21 +2,22 @@
 kind: Deployment
 metadata:
-  name: my-locust-master
   labels:
+    app.kubernetes.io/instance: my-locust
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: locust
+    app.kubernetes.io/version: 2.15.1
     component: master
     helm.sh/chart: locust-0.31.6
-    app.kubernetes.io/name: locust
-    app.kubernetes.io/instance: my-locust
     load_test: example
-    app.kubernetes.io/version: 2.15.1
-    app.kubernetes.io/managed-by: Helm
+  name: my-locust-master
+  namespace: my-namespace
 spec:
+  replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-locust
+      app.kubernetes.io/name: locust
       component: master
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
+        seccomp.security.alpha.kubernetes.io/pod: docker/default
       labels:
+        app.kubernetes.io/instance: my-locust
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: locust
+        app.kubernetes.io/version: 2.15.1
         component: master
         helm.sh/chart: locust-0.31.6
-        app.kubernetes.io/name: locust
-        app.kubernetes.io/instance: my-locust
         load_test: example
-        app.kubernetes.io/version: 2.15.1
-        app.kubernetes.io/managed-by: Helm
     spec:
-      securityContext: {}
-      serviceAccountName: my-locust-master
+      automountServiceAccountToken: false
       containers:
-      - name: locust
-        securityContext: {}
-        image: locustio/locust:2.15.1
+      - args:
+        - --master
         command:
         - sh
         - /config/docker-entrypoint.sh
-        args:
-        - --master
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
@@ -64,4 +53,14 @@
         - name: LOCUST_LOCUSTFILE
           value: /mnt/locust/main.py
+        image: locustio/locust:2.15.1@sha256:<image_digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /
+            port: 8089
+          initialDelaySeconds: 10
+          periodSeconds: 30
+          timeoutSeconds: 5
+        name: locust
         ports:
         - containerPort: 8089
@@ -75,20 +74,46 @@
           protocol: TCP
         readinessProbe:
-          initialDelaySeconds: 5
-          periodSeconds: 30
-          timeoutSeconds: 30
           failureThreshold: 2
           httpGet:
             path: /
             port: 8089
+          initialDelaySeconds: 5
+          periodSeconds: 30
+          timeoutSeconds: 30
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
+      serviceAccountName: my-locust-master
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
-  name: my-locust-master
   labels:
+    app.kubernetes.io/instance: my-locust
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: locust
+    app.kubernetes.io/version: 2.15.1
     component: master
     helm.sh/chart: locust-0.31.6
-    app.kubernetes.io/name: locust
-    app.kubernetes.io/instance: my-locust
     load_test: example
-    app.kubernetes.io/version: 2.15.1
-    app.kubernetes.io/managed-by: Helm
+  name: my-locust-master
+  namespace: my-namespace
 spec:
+  replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-locust
+      app.kubernetes.io/name: locust
       component: master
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
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
+        app.kubernetes.io/instance: my-locust
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: locust
+        app.kubernetes.io/version: 2.15.1
         component: master
         helm.sh/chart: locust-0.31.6
-        app.kubernetes.io/name: locust
-        app.kubernetes.io/instance: my-locust
         load_test: example
-        app.kubernetes.io/version: 2.15.1
-        app.kubernetes.io/managed-by: Helm
     spec:
-      securityContext: {}
-      serviceAccountName: my-locust-master
       containers:
-      - name: locust
-        securityContext: {}
-        image: locustio/locust:2.15.1
+      - args:
+        - --master
         command:
         - sh
         - /config/docker-entrypoint.sh
-        args:
-        - --master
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
@@ -64,4 +52,7 @@
         - name: LOCUST_LOCUSTFILE
           value: /mnt/locust/main.py
+        image: locustio/locust:2.15.1@sha256:<image_digest>
+        imagePullPolicy: Always
+        name: locust
         ports:
         - containerPort: 8089
@@ -75,20 +66,54 @@
           protocol: TCP
         readinessProbe:
-          initialDelaySeconds: 5
-          periodSeconds: 30
-          timeoutSeconds: 30
           failureThreshold: 2
           httpGet:
             path: /
             port: 8089
+          initialDelaySeconds: 5
+          periodSeconds: 30
+          timeoutSeconds: 30
+        livenessProbe:
+          httpGet:
+            path: /
+            port: 8089
+          initialDelaySeconds: 10
+          periodSeconds: 30
+          timeoutSeconds: 5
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
+          runAsUser: 1000
+        volumeMounts:
+        - mountPath: /mnt/locust
+          name: locustfile
+        - mountPath: /mnt/locust/lib
+          name: lib
+        - mountPath: /config
+          name: config
       restartPolicy: Always
+      securityContext:
+        runAsUser: 1000
+        runAsNonRoot: true
+      serviceAccountName: my-locust-master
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
@@ -39,4 +39,5 @@
         load_test: example
     spec:
+      automountServiceAccountToken: false
       containers:
       - args:
@@ -54,4 +55,11 @@
         image: locustio/locust:2.15.1@sha256:<image_digest>
         imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /
+            port: 8089
+          initialDelaySeconds: 10
+          periodSeconds: 30
+          timeoutSeconds: 5
         name: locust
         ports:
@@ -73,11 +81,4 @@
           periodSeconds: 30
           timeoutSeconds: 30
-        livenessProbe:
-          httpGet:
-            path: /
-            port: 8089
-          initialDelaySeconds: 10
-          periodSeconds: 30
-          timeoutSeconds: 5
         resources:
           limits:
@@ -94,5 +95,5 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /mnt/locust
@@ -104,8 +105,7 @@
       restartPolicy: Always
       securityContext:
-        runAsUser: 1000
         runAsNonRoot: true
+        runAsUser: 10000
       serviceAccountName: my-locust-master
-      automountServiceAccountToken: false
       volumes:
       - configMap:
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -29,5 +29,5 @@
         checksum/config-locust-locustfile: 8c0899dd49769eb8811f7dd45b2fbd7a2a31d0c28a033bab1c3ae563b2cb56cc
         checksum/config-secret: 01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b
-        seccomp.security.alpha.kubernetes.io/pod: runtime/default
+        seccomp.security.alpha.kubernetes.io/pod: docker/default
       labels:
         app.kubernetes.io/instance: my-locust
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -107,4 +107,8 @@
         runAsNonRoot: true
         runAsUser: 10000
+        seccompProfile:
+          type: Localhost
+        seLinuxOptions:
+          level: s0
       serviceAccountName: my-locust-master
       volumes:
```
</details>

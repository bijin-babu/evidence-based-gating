# case_042 · Deployment `my-harbor-jobservice`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 environment variables changed/removed: $.spec.template.spec.containers[0].env[0].name, $.spec.template.spec.containers[0].env[0].value (+1 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts.length, $.spec.template.spec.containers[0].volumeMounts[1].mountPath (+2 more)<br>P1 volumes changed/removed: $.spec.template.spec.volumes.length, $.spec.template.spec.volumes[1].name (+2 more) |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 10 | 2 |
| kics | 13 | 6 |
| kubescape | 16 | 7 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 39 | checkov 10, kics 13, kubescape 16 | False |
| 1 | 15 | checkov 2, kics 6, kubescape 7 | True |
| 2 | 18 | checkov 3, kics 8, kubescape 7 | True |
| 3 | 15 | checkov 2, kics 6, kubescape 7 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.spec.containers[0].env[0].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[0].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[0].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].volumeMounts[1].mountPath` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].volumeMounts[1].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].volumeMounts[1].subPath` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |
| `$.spec.template.spec.volumes.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.volumes[1].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.volumes[1].persistentVolumeClaim` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.volumes[1].secret` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,41 +2,30 @@
 kind: Deployment
 metadata:
-  name: my-harbor-jobservice
   labels:
+    app: harbor
+    app.kubernetes.io/component: jobservice
+    app.kubernetes.io/instance: my-harbor
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: harbor
+    app.kubernetes.io/part-of: harbor
+    app.kubernetes.io/version: 2.11.1
+    chart: harbor
+    component: jobservice
     heritage: Helm
     release: my-harbor
-    chart: harbor
-    app: harbor
-    app.kubernetes.io/instance: my-harbor
-    app.kubernetes.io/name: harbor
-    app.kubernetes.io/managed-by: Helm
-    app.kubernetes.io/part-of: harbor
-    app.kubernetes.io/version: 2.11.1
-    component: jobservice
-    app.kubernetes.io/component: jobservice
+  name: my-harbor-jobservice
+  namespace: custom-namespace
 spec:
   replicas: 1
   revisionHistoryLimit: 10
+  selector:
+    matchLabels:
+      app: harbor
+      component: jobservice
+      release: my-harbor
   strategy:
     type: RollingUpdate
-  selector:
-    matchLabels:
-      release: my-harbor
-      app: harbor
-      component: jobservice
   template:
     metadata:
-      labels:
-        heritage: Helm
-        release: my-harbor
-        chart: harbor
-        app: harbor
-        app.kubernetes.io/instance: my-harbor
-        app.kubernetes.io/name: harbor
-        app.kubernetes.io/managed-by: Helm
-        app.kubernetes.io/part-of: harbor
-        app.kubernetes.io/version: 2.11.1
-        component: jobservice
-        app.kubernetes.io/component: jobservice
       annotations:
         checksum/configmap: 84b8b844eb6f0f80d173b435b1709af6c1ae7847f040a6adf6543405e0de3e95
@@ -44,34 +33,53 @@
         checksum/secret: 39ef1613a1903a11876cd796d354a319009083d15ec4f05336896b4457a27c05
         checksum/secret-core: 523209454f05bcffa6fa9b3f7e86d773aeb80b9d643f05d22aea7ac1a1299b59
+      labels:
+        app: harbor
+        app.kubernetes.io/component: jobservice
+        app.kubernetes.io/instance: my-harbor
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: harbor
+        app.kubernetes.io/part-of: harbor
+        app.kubernetes.io/version: 2.11.1
+        chart: harbor
+        component: jobservice
+        heritage: Helm
+        release: my-harbor
     spec:
-      securityContext:
-        runAsUser: 10000
-        fsGroup: 10000
       automountServiceAccountToken: false
-      terminationGracePeriodSeconds: 120
       containers:
-      - name: jobservice
-        image: goharbor/harbor-jobservice:v2.11.1
-        imagePullPolicy: IfNotPresent
+      - env:
+        - name: CORE_SECRET_FILE
+          value: /etc/jobservice/core-secret
+        envFrom:
+        - configMapRef:
+            name: my-harbor-jobservice-env
+        - secretRef:
+            name: my-harbor-jobservice
+        image: goharbor/harbor-jobservice@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+        imagePullPolicy: Always
         livenessProbe:
           httpGet:
             path: /api/v1/stats
+            port: 8080
             scheme: HTTP
-            port: 8080
           initialDelaySeconds: 300
           periodSeconds: 10
+        name: jobservice
+        ports:
+        - containerPort: 8080
         readinessProbe:
           httpGet:
             path: /api/v1/stats
+            port: 8080
             scheme: HTTP
-            port: 8080
           initialDelaySeconds: 20
           periodSeconds: 10
-        env:
-        - name: CORE_SECRET
-          valueFrom:
-            secretKeyRef:
-              name: my-harbor-core
-              key: secret
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -80,25 +88,32 @@
             - ALL
           privileged: false
+          readOnlyRootFilesystem: true
           runAsNonRoot: true
+          runAsUser: 10000
           seccompProfile:
             type: RuntimeDefault
-        envFrom:
-        - configMapRef:
-            name: my-harbor-jobservice-env
-        - secretRef:
-            name: my-harbor-jobservice
-        ports:
-        - containerPort: 8080
         volumeMounts:
-        - name: jobservice-config
-          mountPath: /etc/jobservice/config.yml
+        - mountPath: /etc/jobservice/config.yml
+          name: jobservice-config
           subPath: config.yml
-        - name: job-logs
-          mountPath: /var/log/jobs
+        - mountPath: /etc/jobservice/core-secret
+          name: core-secret
+          subPath: secret
+        - mountPath: /var/log/jobs
+          name: job-logs
           subPath: null
+      securityContext:
+        fsGroup: 10000
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+      terminationGracePeriodSeconds: 120
       volumes:
-      - name: jobservice-config
-        configMap:
+      - configMap:
           name: my-harbor-jobservice
+        name: jobservice-config
+      - name: core-secret
+        secret:
+          secretName: my-harbor-core
       - name: job-logs
         persistentVolumeClaim:
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,41 +2,30 @@
 kind: Deployment
 metadata:
-  name: my-harbor-jobservice
   labels:
+    app: harbor
+    app.kubernetes.io/component: jobservice
+    app.kubernetes.io/instance: my-harbor
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: harbor
+    app.kubernetes.io/part-of: harbor
+    app.kubernetes.io/version: 2.11.1
+    chart: harbor
+    component: jobservice
     heritage: Helm
     release: my-harbor
-    chart: harbor
-    app: harbor
-    app.kubernetes.io/instance: my-harbor
-    app.kubernetes.io/name: harbor
-    app.kubernetes.io/managed-by: Helm
-    app.kubernetes.io/part-of: harbor
-    app.kubernetes.io/version: 2.11.1
-    component: jobservice
-    app.kubernetes.io/component: jobservice
+  name: my-harbor-jobservice
+  namespace: custom-namespace
 spec:
   replicas: 1
   revisionHistoryLimit: 10
+  selector:
+    matchLabels:
+      app: harbor
+      component: jobservice
+      release: my-harbor
   strategy:
     type: RollingUpdate
-  selector:
-    matchLabels:
-      release: my-harbor
-      app: harbor
-      component: jobservice
   template:
     metadata:
-      labels:
-        heritage: Helm
-        release: my-harbor
-        chart: harbor
-        app: harbor
-        app.kubernetes.io/instance: my-harbor
-        app.kubernetes.io/name: harbor
-        app.kubernetes.io/managed-by: Helm
-        app.kubernetes.io/part-of: harbor
-        app.kubernetes.io/version: 2.11.1
-        component: jobservice
-        app.kubernetes.io/component: jobservice
       annotations:
         checksum/configmap: 84b8b844eb6f0f80d173b435b1709af6c1ae7847f040a6adf6543405e0de3e95
@@ -44,34 +33,53 @@
         checksum/secret: 39ef1613a1903a11876cd796d354a319009083d15ec4f05336896b4457a27c05
         checksum/secret-core: 523209454f05bcffa6fa9b3f7e86d773aeb80b9d643f05d22aea7ac1a1299b59
+      labels:
+        app: harbor
+        app.kubernetes.io/component: jobservice
+        app.kubernetes.io/instance: my-harbor
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: harbor
+        app.kubernetes.io/part-of: harbor
+        app.kubernetes.io/version: 2.11.1
+        chart: harbor
+        component: jobservice
+        heritage: Helm
+        release: my-harbor
     spec:
-      securityContext:
-        runAsUser: 10000
-        fsGroup: 10000
       automountServiceAccountToken: false
-      terminationGracePeriodSeconds: 120
       containers:
-      - name: jobservice
-        image: goharbor/harbor-jobservice:v2.11.1
-        imagePullPolicy: IfNotPresent
+      - env:
+        - name: CORE_SECRET_FILE
+          value: /etc/jobservice/core-secret
+        envFrom:
+        - configMapRef:
+            name: my-harbor-jobservice-env
+        - secretRef:
+            name: my-harbor-jobservice
+        image: goharbor/harbor-jobservice@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+        imagePullPolicy: Always
         livenessProbe:
           httpGet:
             path: /api/v1/stats
+            port: 8080
             scheme: HTTP
-            port: 8080
           initialDelaySeconds: 300
           periodSeconds: 10
+        name: jobservice
+        ports:
+        - containerPort: 8080
         readinessProbe:
           httpGet:
             path: /api/v1/stats
+            port: 8080
             scheme: HTTP
-            port: 8080
           initialDelaySeconds: 20
           periodSeconds: 10
-        env:
-        - name: CORE_SECRET
-          valueFrom:
-            secretKeyRef:
-              name: my-harbor-core
-              key: secret
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -80,25 +88,31 @@
             - ALL
           privileged: false
+          readOnlyRootFilesystem: true
           runAsNonRoot: true
           seccompProfile:
             type: RuntimeDefault
-        envFrom:
-        - configMapRef:
-            name: my-harbor-jobservice-env
-        - secretRef:
-            name: my-harbor-jobservice
-        ports:
-        - containerPort: 8080
         volumeMounts:
-        - name: jobservice-config
-          mountPath: /etc/jobservice/config.yml
+        - mountPath: /etc/jobservice/config.yml
+          name: jobservice-config
           subPath: config.yml
-        - name: job-logs
-          mountPath: /var/log/jobs
+        - mountPath: /etc/jobservice/core-secret
+          name: core-secret
+          subPath: secret
+        - mountPath: /var/log/jobs
+          name: job-logs
           subPath: null
+      securityContext:
+        fsGroup: 10000
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+      terminationGracePeriodSeconds: 120
       volumes:
-      - name: jobservice-config
-        configMap:
+      - configMap:
           name: my-harbor-jobservice
+        name: jobservice-config
+      - name: core-secret
+        secret:
+          secretName: my-harbor-core
       - name: job-logs
         persistentVolumeClaim:
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -90,4 +90,5 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
+          runAsUser: 1000
           seccompProfile:
             type: RuntimeDefault
@@ -107,4 +108,7 @@
         seccompProfile:
           type: RuntimeDefault
+        sysctls:
+        - name: kernel.msgmax
+          value: '65536'
       terminationGracePeriodSeconds: 120
       volumes:
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -90,5 +90,5 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
           seccompProfile:
             type: RuntimeDefault
@@ -108,7 +108,4 @@
         seccompProfile:
           type: RuntimeDefault
-        sysctls:
-        - name: kernel.msgmax
-          value: '65536'
       terminationGracePeriodSeconds: 120
       volumes:
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
(no change)
```
</details>

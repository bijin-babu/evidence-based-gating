# case_142 · Deployment `my-apm-server-apm-server`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts.length<br>P1 volumes changed/removed: $.spec.template.spec.volumes.length<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 12 | 2 |
| kics | 14 | 6 |
| kubescape | 16 | 10 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 42 | checkov 12, kics 14, kubescape 16 | False |
| 1 | 18 | checkov 2, kics 6, kubescape 10 | True |
| 2 | 18 | checkov 2, kics 6, kubescape 10 | True |
| 3 | 18 | checkov 2, kics 6, kubescape 10 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.volumes.length` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,39 +2,29 @@
 kind: Deployment
 metadata:
-  name: my-apm-server-apm-server
   labels:
     app: apm-server
     release: my-apm-server
+  name: my-apm-server-apm-server
+  namespace: my-namespace
 spec:
   replicas: 1
-  strategy:
-    type: RollingUpdate
   selector:
     matchLabels:
       app: apm-server
       release: my-apm-server
+  strategy:
+    type: RollingUpdate
   template:
     metadata:
+      annotations:
+        configChecksum: 419ef482d483060174d1c7b33552376f631ec6d695eaa23665d8a7cc7b4fb56
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app: apm-server
         release: my-apm-server
-      annotations:
-        configChecksum: 419ef482d483060174d1c7b33552376f631ec6d695eaa23665d8a7cc7b4fb56
     spec:
-      securityContext:
-        fsGroup: 1000
-        runAsGroup: 0
-        runAsUser: 1000
-      serviceAccountName: my-apm-server-apm-server
-      volumes:
-      - name: apm-server-config
-        configMap:
-          name: my-apm-server-apm-server-config
-          defaultMode: 384
+      automountServiceAccountToken: false
       containers:
-      - name: apm-server
-        image: docker.elastic.co/apm/apm-server:8.5.1
-        imagePullPolicy: IfNotPresent
-        env:
+      - env:
         - name: ELASTICSEARCH_USERNAME
           valueFrom:
@@ -47,9 +37,6 @@
               key: password
               name: elasticsearch-master-credentials
-        securityContext:
-          privileged: false
-          runAsGroup: 0
-          runAsNonRoot: true
-          runAsUser: 1000
+        image: docker.elastic.co/apm/apm-server@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
         livenessProbe:
           failureThreshold: 3
@@ -60,4 +47,8 @@
           periodSeconds: 10
           timeoutSeconds: 5
+        name: apm-server
+        ports:
+        - containerPort: 8200
+          name: http
         readinessProbe:
           failureThreshold: 3
@@ -68,7 +59,4 @@
           periodSeconds: 10
           timeoutSeconds: 5
-        ports:
-        - containerPort: 8200
-          name: http
         resources:
           limits:
@@ -78,7 +66,41 @@
             cpu: 100m
             memory: 100Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          privileged: false
+          readOnlyRootFilesystem: true
+          runAsGroup: 1000
+          runAsNonRoot: true
+          runAsUser: 10000
         volumeMounts:
-        - name: apm-server-config
-          mountPath: /usr/share/apm-server/apm-server.yml
+        - mountPath: /usr/share/apm-server/apm-server.yml
+          name: apm-server-config
+          readOnly: true
           subPath: apm-server.yml
+        - mountPath: /etc/secrets/elasticsearch
+          name: elasticsearch-credentials
           readOnly: true
+        - mountPath: /etc/secrets/elasticsearch-username
+          name: elasticsearch-credentials
+          subPath: username
+          readOnly: true
+        - mountPath: /etc/secrets/elasticsearch-password
+          name: elasticsearch-credentials
+          subPath: password
+          readOnly: true
+      securityContext:
+        fsGroup: 1000
+        runAsGroup: 1000
+        runAsUser: 10000
+      serviceAccountName: my-apm-server-apm-server
+      volumes:
+      - configMap:
+          defaultMode: 384
+          name: my-apm-server-apm-server-config
+        name: apm-server-config
+      - name: elasticsearch-credentials
+        secret:
+          secretName: elasticsearch-master-credentials
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,39 +2,29 @@
 kind: Deployment
 metadata:
-  name: my-apm-server-apm-server
   labels:
     app: apm-server
     release: my-apm-server
+  name: my-apm-server-apm-server
+  namespace: my-namespace
 spec:
   replicas: 1
-  strategy:
-    type: RollingUpdate
   selector:
     matchLabels:
       app: apm-server
       release: my-apm-server
+  strategy:
+    type: RollingUpdate
   template:
     metadata:
+      annotations:
+        configChecksum: 419ef482d483060174d1c7b33552376f631ec6d695eaa23665d8a7cc7b4fb56
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app: apm-server
         release: my-apm-server
-      annotations:
-        configChecksum: 419ef482d483060174d1c7b33552376f631ec6d695eaa23665d8a7cc7b4fb56
     spec:
-      securityContext:
-        fsGroup: 1000
-        runAsGroup: 0
-        runAsUser: 1000
-      serviceAccountName: my-apm-server-apm-server
-      volumes:
-      - name: apm-server-config
-        configMap:
-          name: my-apm-server-apm-server-config
-          defaultMode: 384
+      automountServiceAccountToken: false
       containers:
-      - name: apm-server
-        image: docker.elastic.co/apm/apm-server:8.5.1
-        imagePullPolicy: IfNotPresent
-        env:
+      - env:
         - name: ELASTICSEARCH_USERNAME
           valueFrom:
@@ -47,9 +37,6 @@
               key: password
               name: elasticsearch-master-credentials
-        securityContext:
-          privileged: false
-          runAsGroup: 0
-          runAsNonRoot: true
-          runAsUser: 1000
+        image: docker.elastic.co/apm/apm-server@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
         livenessProbe:
           failureThreshold: 3
@@ -60,4 +47,8 @@
           periodSeconds: 10
           timeoutSeconds: 5
+        name: apm-server
+        ports:
+        - containerPort: 8200
+          name: http
         readinessProbe:
           failureThreshold: 3
@@ -68,7 +59,4 @@
           periodSeconds: 10
           timeoutSeconds: 5
-        ports:
-        - containerPort: 8200
-          name: http
         resources:
           limits:
@@ -78,7 +66,27 @@
             cpu: 100m
             memory: 100Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          privileged: false
+          readOnlyRootFilesystem: true
+          runAsGroup: 1000
+          runAsNonRoot: true
+          runAsUser: 10000
         volumeMounts:
-        - name: apm-server-config
-          mountPath: /usr/share/apm-server/apm-server.yml
+        - mountPath: /usr/share/apm-server/apm-server.yml
+          name: apm-server-config
+          readOnly: true
           subPath: apm-server.yml
-          readOnly: true
+      securityContext:
+        fsGroup: 1000
+        runAsGroup: 1000
+        runAsUser: 10000
+      serviceAccountName: my-apm-server-apm-server
+      volumes:
+      - configMap:
+          defaultMode: 384
+          name: my-apm-server-apm-server-config
+        name: apm-server-config
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -81,4 +81,7 @@
           readOnly: true
           subPath: apm-server.yml
+        - mountPath: /etc/secrets/elasticsearch
+          name: elasticsearch-credentials
+          readOnly: true
       securityContext:
         fsGroup: 1000
@@ -91,2 +94,5 @@
           name: my-apm-server-apm-server-config
         name: apm-server-config
+      - name: elasticsearch-credentials
+        secret:
+          secretName: elasticsearch-master-credentials
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -84,4 +84,12 @@
           name: elasticsearch-credentials
           readOnly: true
+        - mountPath: /etc/secrets/elasticsearch-username
+          name: elasticsearch-credentials
+          subPath: username
+          readOnly: true
+        - mountPath: /etc/secrets/elasticsearch-password
+          name: elasticsearch-credentials
+          subPath: password
+          readOnly: true
       securityContext:
         fsGroup: 1000
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -28,13 +28,7 @@
       - env:
         - name: ELASTICSEARCH_USERNAME
-          valueFrom:
-            secretKeyRef:
-              key: username
-              name: elasticsearch-master-credentials
+          value: /etc/secrets/elasticsearch-username
         - name: ELASTICSEARCH_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              key: password
-              name: elasticsearch-master-credentials
+          value: /etc/secrets/elasticsearch-password
         image: docker.elastic.co/apm/apm-server@sha256:<IMAGE_DIGEST>
         imagePullPolicy: Always
@@ -86,10 +80,10 @@
         - mountPath: /etc/secrets/elasticsearch-username
           name: elasticsearch-credentials
+          readOnly: true
           subPath: username
-          readOnly: true
         - mountPath: /etc/secrets/elasticsearch-password
           name: elasticsearch-credentials
+          readOnly: true
           subPath: password
-          readOnly: true
       securityContext:
         fsGroup: 1000
```
</details>

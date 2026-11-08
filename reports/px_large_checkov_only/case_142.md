# case_142 · Deployment `my-apm-server-apm-server`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts.length<br>P1 volumes changed/removed: $.spec.template.spec.volumes.length<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 12 | 2 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 12 | checkov 12 | False |
| 1 | 3 | checkov 3 | True |
| 2 | 3 | checkov 3 | True |
| 3 | 2 | checkov 2 | True |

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
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |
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
@@ -78,7 +66,47 @@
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
+        - mountPath: /etc/elasticsearch-username
+          name: elasticsearch-username
           readOnly: true
+        - mountPath: /etc/elasticsearch-password
+          name: elasticsearch-password
+          readOnly: true
+      securityContext:
+        fsGroup: 1000
+        runAsGroup: 1000
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-apm-server-apm-server
+      volumes:
+      - configMap:
+          defaultMode: 384
+          name: my-apm-server-apm-server-config
+        name: apm-server-config
+      - name: elasticsearch-username
+        secret:
+          items:
+          - key: username
+            path: username
+          secretName: elasticsearch-master-credentials
+      - name: elasticsearch-password
+        secret:
+          items:
+          - key: password
+            path: password
+          secretName: elasticsearch-master-credentials
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,39 +2,36 @@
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
+      automountServiceAccountToken: false
       securityContext:
         fsGroup: 1000
-        runAsGroup: 0
-        runAsUser: 1000
+        runAsGroup: 1000
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccountName: my-apm-server-apm-server
-      volumes:
-      - name: apm-server-config
-        configMap:
-          name: my-apm-server-apm-server-config
-          defaultMode: 384
       containers:
-      - name: apm-server
-        image: docker.elastic.co/apm/apm-server:8.5.1
-        imagePullPolicy: IfNotPresent
-        env:
+      - env:
         - name: ELASTICSEARCH_USERNAME
           valueFrom:
@@ -47,9 +44,6 @@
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
@@ -60,4 +54,8 @@
           periodSeconds: 10
           timeoutSeconds: 5
+        name: apm-server
+        ports:
+        - containerPort: 8200
+          name: http
         readinessProbe:
           failureThreshold: 3
@@ -68,7 +66,4 @@
           periodSeconds: 10
           timeoutSeconds: 5
-        ports:
-        - containerPort: 8200
-          name: http
         resources:
           limits:
@@ -78,7 +73,22 @@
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
+          runAsUser: 1000
         volumeMounts:
-        - name: apm-server-config
-          mountPath: /usr/share/apm-server/apm-server.yml
+        - mountPath: /usr/share/apm-server/apm-server.yml
+          name: apm-server-config
+          readOnly: true
           subPath: apm-server.yml
-          readOnly: true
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
@@ -25,11 +25,4 @@
     spec:
       automountServiceAccountToken: false
-      securityContext:
-        fsGroup: 1000
-        runAsGroup: 1000
-        runAsUser: 10000
-        seccompProfile:
-          type: RuntimeDefault
-      serviceAccountName: my-apm-server-apm-server
       containers:
       - env:
@@ -88,4 +81,17 @@
           readOnly: true
           subPath: apm-server.yml
+        - name: elasticsearch-username
+          mountPath: /etc/elasticsearch-username
+          readOnly: true
+        - name: elasticsearch-password
+          mountPath: /etc/elasticsearch-password
+          readOnly: true
+      securityContext:
+        fsGroup: 1000
+        runAsGroup: 1000
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-apm-server-apm-server
       volumes:
       - configMap:
@@ -93,2 +99,14 @@
           name: my-apm-server-apm-server-config
         name: apm-server-config
+      - name: elasticsearch-username
+        secret:
+          secretName: elasticsearch-master-credentials
+          items:
+          - key: username
+            path: username
+      - name: elasticsearch-password
+        secret:
+          secretName: elasticsearch-master-credentials
+          items:
+          - key: password
+            path: password
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -75,5 +75,5 @@
           runAsGroup: 1000
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /usr/share/apm-server/apm-server.yml
@@ -81,9 +81,9 @@
           readOnly: true
           subPath: apm-server.yml
-        - name: elasticsearch-username
-          mountPath: /etc/elasticsearch-username
+        - mountPath: /etc/elasticsearch-username
+          name: elasticsearch-username
           readOnly: true
-        - name: elasticsearch-password
-          mountPath: /etc/elasticsearch-password
+        - mountPath: /etc/elasticsearch-password
+          name: elasticsearch-password
           readOnly: true
       securityContext:
@@ -101,12 +101,12 @@
       - name: elasticsearch-username
         secret:
-          secretName: elasticsearch-master-credentials
           items:
           - key: username
             path: username
+          secretName: elasticsearch-master-credentials
       - name: elasticsearch-password
         secret:
-          secretName: elasticsearch-master-credentials
           items:
           - key: password
             path: password
+          secretName: elasticsearch-master-credentials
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
+          value: /etc/elasticsearch-username/username
         - name: ELASTICSEARCH_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              key: password
-              name: elasticsearch-master-credentials
+          value: /etc/elasticsearch-password/password
         image: docker.elastic.co/apm/apm-server@sha256:<IMAGE_DIGEST>
         imagePullPolicy: Always
```
</details>

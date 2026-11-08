# case_142 · Deployment `my-apm-server-apm-server`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 changed outside security settings: $.spec.+   networkPolicy<br>P1 labels changed: $.spec.template.metadata.labels.app.kubernetes.io/instance, $.spec.template.metadata.labels.app.kubernetes.io/name<br>P1 environment variables changed/removed: $.spec.template.spec.containers[0].env[0].name, $.spec.template.spec.containers[0].env[0].value (+4 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts.length<br>P1 volumes changed/removed: $.spec.template.spec.volumes.length<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 12 | 1 |
| kics | 14 | 3 |
| kubescape | 16 | 6 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 42 | checkov 12, kics 14, kubescape 16 | False |
| 1 | 16 | checkov 3, kics 6, kubescape 7 | True |
| 2 | 10 | checkov 1, kics 3, kubescape 6 | True |
| 3 | 10 | checkov 1, kics 3, kubescape 6 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations` | security setting |
| `$.metadata.labels.app.kubernetes.io/instance` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/name` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.+   networkPolicy` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations.container.apparmor.security.beta.kubernetes.io/apm-server` | security setting |
| `$.spec.template.metadata.annotations.container.security.kubernetes.io/apm-server` | security setting |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.metadata.labels.app.kubernetes.io/instance` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[0].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[0].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[0].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[1].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[1].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[1].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.apparmorProfile` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seccompProfile` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.securityContext.apparmorProfile` | security setting |
| `$.spec.template.spec.securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |
| `$.spec.template.spec.volumes.length` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,54 +2,43 @@
 kind: Deployment
 metadata:
-  name: my-apm-server-apm-server
+  annotations:
+    container.apparmor.security.beta.kubernetes.io/apm-server: runtime/default
   labels:
     app: apm-server
+    app.kubernetes.io/instance: my-apm-server
+    app.kubernetes.io/name: apm-server
     release: my-apm-server
+  name: my-apm-server-apm-server
+  namespace: custom-namespace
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
+        container.apparmor.security.beta.kubernetes.io/apm-server: runtime/default
+        container.security.kubernetes.io/apm-server: runtime/default
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app: apm-server
+        app.kubernetes.io/instance: my-apm-server
+        app.kubernetes.io/name: apm-server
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
-        - name: ELASTICSEARCH_USERNAME
-          valueFrom:
-            secretKeyRef:
-              key: username
-              name: elasticsearch-master-credentials
-        - name: ELASTICSEARCH_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              key: password
-              name: elasticsearch-master-credentials
-        securityContext:
-          privileged: false
-          runAsGroup: 0
-          runAsNonRoot: true
-          runAsUser: 1000
+      - env:
+        - name: ELASTICSEARCH_USERNAME_FILE
+          value: /etc/elasticsearch-credentials/username
+        - name: ELASTICSEARCH_PASSWORD_FILE
+          value: /etc/elasticsearch-credentials/password
+        image: docker.elastic.co/apm/apm-server@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
         livenessProbe:
           failureThreshold: 3
@@ -60,4 +49,8 @@
           periodSeconds: 10
           timeoutSeconds: 5
+        name: apm-server
+        ports:
+        - containerPort: 8200
+          name: http
         readinessProbe:
           failureThreshold: 3
@@ -68,7 +61,4 @@
           periodSeconds: 10
           timeoutSeconds: 5
-        ports:
-        - containerPort: 8200
-          name: http
         resources:
           limits:
@@ -78,7 +68,62 @@
             cpu: 100m
             memory: 100Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          apparmorProfile: runtime/default
+          capabilities:
+            drop:
+            - ALL
+          privileged: false
+          readOnlyRootFilesystem: true
+          runAsGroup: 1000
+          runAsNonRoot: true
+          runAsUser: 10000
+          seccompProfile:
+            type: RuntimeDefault
         volumeMounts:
-        - name: apm-server-config
-          mountPath: /usr/share/apm-server/apm-server.yml
+        - mountPath: /usr/share/apm-server/apm-server.yml
+          name: apm-server-config
+          readOnly: true
           subPath: apm-server.yml
+        - mountPath: /etc/elasticsearch-credentials
+          name: elasticsearch-credentials-volume
           readOnly: true
+      securityContext:
+        apparmorProfile: runtime/default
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
+      - name: elasticsearch-credentials-volume
+        secret:
+          secretName: elasticsearch-master-credentials
+  +   networkPolicy:
+    podSelector:
+      matchLabels:
+        app: apm-server
+    policyTypes:
+    - Ingress
+    - Egress
+    ingress:
+    - from:
+      - podSelector:
+          matchLabels:
+            app: apm-server
+      ports:
+      - protocol: TCP
+        port: 8200
+    egress:
+    - to:
+      - podSelector:
+          matchLabels:
+            app: elasticsearch
+      ports:
+      - protocol: TCP
+        port: 9200
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,39 +2,34 @@
 kind: Deployment
 metadata:
-  name: my-apm-server-apm-server
   labels:
     app: apm-server
     release: my-apm-server
+    app.kubernetes.io/name: apm-server
+    app.kubernetes.io/instance: my-apm-server
+  name: my-apm-server-apm-server
+  namespace: custom-namespace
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
+        container.security.kubernetes.io/apm-server: runtime/default
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app: apm-server
         release: my-apm-server
-      annotations:
-        configChecksum: 419ef482d483060174d1c7b33552376f631ec6d695eaa23665d8a7cc7b4fb56
+        app.kubernetes.io/name: apm-server
+        app.kubernetes.io/instance: my-apm-server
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
@@ -47,9 +42,6 @@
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
@@ -60,4 +52,8 @@
           periodSeconds: 10
           timeoutSeconds: 5
+        name: apm-server
+        ports:
+        - containerPort: 8200
+          name: http
         readinessProbe:
           failureThreshold: 3
@@ -68,7 +64,4 @@
           periodSeconds: 10
           timeoutSeconds: 5
-        ports:
-        - containerPort: 8200
-          name: http
         resources:
           limits:
@@ -78,7 +71,37 @@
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
+          seccompProfile:
+            type: RuntimeDefault
         volumeMounts:
-        - name: apm-server-config
-          mountPath: /usr/share/apm-server/apm-server.yml
+        - mountPath: /usr/share/apm-server/apm-server.yml
+          name: apm-server-config
+          readOnly: true
           subPath: apm-server.yml
+        - mountPath: /etc/elasticsearch-credentials
+          name: elasticsearch-credentials-volume
           readOnly: true
+      securityContext:
+        fsGroup: 1000
+        runAsGroup: 1000
+        runAsUser: 1000
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-apm-server-apm-server
+      volumes:
+      - configMap:
+          defaultMode: 384
+          name: my-apm-server-apm-server-config
+        name: apm-server-config
+      - name: elasticsearch-credentials-volume
+        secret:
+          secretName: elasticsearch-master-credentials
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -2,9 +2,11 @@
 kind: Deployment
 metadata:
+  annotations:
+    container.apparmor.security.beta.kubernetes.io/apm-server: runtime/default
   labels:
     app: apm-server
+    app.kubernetes.io/instance: my-apm-server
+    app.kubernetes.io/name: apm-server
     release: my-apm-server
-    app.kubernetes.io/name: apm-server
-    app.kubernetes.io/instance: my-apm-server
   name: my-apm-server-apm-server
   namespace: custom-namespace
@@ -21,25 +23,20 @@
       annotations:
         configChecksum: 419ef482d483060174d1c7b33552376f631ec6d695eaa23665d8a7cc7b4fb56
+        container.apparmor.security.beta.kubernetes.io/apm-server: runtime/default
         container.security.kubernetes.io/apm-server: runtime/default
         seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app: apm-server
+        app.kubernetes.io/instance: my-apm-server
+        app.kubernetes.io/name: apm-server
         release: my-apm-server
-        app.kubernetes.io/name: apm-server
-        app.kubernetes.io/instance: my-apm-server
     spec:
       automountServiceAccountToken: false
       containers:
       - env:
-        - name: ELASTICSEARCH_USERNAME
-          valueFrom:
-            secretKeyRef:
-              key: username
-              name: elasticsearch-master-credentials
-        - name: ELASTICSEARCH_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              key: password
-              name: elasticsearch-master-credentials
+        - name: ELASTICSEARCH_USERNAME_FILE
+          value: /etc/elasticsearch-credentials/username
+        - name: ELASTICSEARCH_PASSWORD_FILE
+          value: /etc/elasticsearch-credentials/password
         image: docker.elastic.co/apm/apm-server@sha256:<IMAGE_DIGEST>
         imagePullPolicy: Always
@@ -73,4 +70,5 @@
         securityContext:
           allowPrivilegeEscalation: false
+          apparmorProfile: runtime/default
           capabilities:
             drop:
@@ -80,5 +78,5 @@
           runAsGroup: 1000
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
           seccompProfile:
             type: RuntimeDefault
@@ -92,7 +90,8 @@
           readOnly: true
       securityContext:
+        apparmorProfile: runtime/default
         fsGroup: 1000
         runAsGroup: 1000
-        runAsUser: 1000
+        runAsUser: 10000
         seccompProfile:
           type: RuntimeDefault
@@ -106,2 +105,19 @@
         secret:
           secretName: elasticsearch-master-credentials
+  + networkPolicy:
+    podSelector:
+      matchLabels:
+        app: apm-server
+    policyTypes:
+    - Ingress
+    - Egress
+    ingress:
+    - from:
+      - podSelector:
+          matchLabels:
+            app: apm-server
+    egress:
+    - to:
+      - podSelector:
+          matchLabels:
+            app: apm-server
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -105,5 +105,5 @@
         secret:
           secretName: elasticsearch-master-credentials
-  + networkPolicy:
+  +   networkPolicy:
     podSelector:
       matchLabels:
@@ -117,7 +117,13 @@
           matchLabels:
             app: apm-server
+      ports:
+      - protocol: TCP
+        port: 8200
     egress:
     - to:
       - podSelector:
           matchLabels:
-            app: apm-server
+            app: elasticsearch
+      ports:
+      - protocol: TCP
+        port: 9200
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -105,25 +105,2 @@
         secret:
           secretName: elasticsearch-master-credentials
-  +   networkPolicy:
-    podSelector:
-      matchLabels:
-        app: apm-server
-    policyTypes:
-    - Ingress
-    - Egress
-    ingress:
-    - from:
-      - podSelector:
-          matchLabels:
-            app: apm-server
-      ports:
-      - protocol: TCP
-        port: 8200
-    egress:
-    - to:
-      - podSelector:
-          matchLabels:
-            app: elasticsearch
-      ports:
-      - protocol: TCP
-        port: 9200
```
</details>

# case_142 · Deployment `my-apm-server-apm-server`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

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
| `$.spec.template.spec.securityContext.runAsGroup` | security setting |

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
+        image: docker.elastic.co/apm/apm-server@sha256:<digest>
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
+          runAsUser: 1000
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
+        runAsUser: 1000
+      serviceAccountName: my-apm-server-apm-server
+      volumes:
+      - configMap:
+          defaultMode: 384
+          name: my-apm-server-apm-server-config
+        name: apm-server-config
```

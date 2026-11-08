# case_103 · Deployment `my-mimir-distributed-minio`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 changed outside security settings: $.spec.template.metadata.name<br>P1 container image changed: $.spec.template.spec.containers[0].image |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.metadata.name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,16 +2,12 @@
 kind: Deployment
 metadata:
-  name: my-mimir-distributed-minio
   labels:
     app: minio
     chart: minio-5.0.14
+    heritage: Helm
     release: my-mimir-distributed
-    heritage: Helm
+  name: my-mimir-distributed-minio
+  namespace: custom-namespace
 spec:
-  strategy:
-    type: RollingUpdate
-    rollingUpdate:
-      maxSurge: 100%
-      maxUnavailable: 0
   replicas: 1
   selector:
@@ -19,57 +15,85 @@
       app: minio
       release: my-mimir-distributed
+  strategy:
+    rollingUpdate:
+      maxSurge: 100%
+      maxUnavailable: 0
+    type: RollingUpdate
   template:
     metadata:
-      name: my-mimir-distributed-minio
+      annotations:
+        checksum/config: da0589cb54afff50776f2c284b46914687cd98ac458b9e5620a92592b4368c18
+        checksum/secrets: 46a561a6e901b37fff47c861944d919e4f0c92b3d6bd9381adf735674e3b6176
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app: minio
         release: my-mimir-distributed
-      annotations:
-        checksum/secrets: 46a561a6e901b37fff47c861944d919e4f0c92b3d6bd9381adf735674e3b6176
-        checksum/config: da0589cb54afff50776f2c284b46914687cd98ac458b9e5620a92592b4368c18
     spec:
-      securityContext:
-        runAsUser: 1000
-        runAsGroup: 1000
-        fsGroup: 1000
-        fsGroupChangePolicy: OnRootMismatch
-      serviceAccountName: minio-sa
       containers:
-      - name: minio
-        image: quay.io/minio/minio:RELEASE.2023-09-30T07-02-29Z
-        imagePullPolicy: IfNotPresent
-        command:
+      - command:
         - /bin/sh
         - -ce
         - /usr/bin/docker-entrypoint.sh minio server /export -S /etc/minio/certs/
           --address :9000 --console-address :9001
-        volumeMounts:
-        - name: minio-user
-          mountPath: /tmp/credentials
-          readOnly: true
-        - name: export
-          mountPath: /export
-        ports:
-        - name: http
-          containerPort: 9000
-        - name: http-console
-          containerPort: 9001
         env:
         - name: MINIO_ROOT_USER
           valueFrom:
             secretKeyRef:
+              key: rootUser
               name: my-mimir-distributed-minio
-              key: rootUser
         - name: MINIO_ROOT_PASSWORD
           valueFrom:
             secretKeyRef:
+              key: rootPassword
               name: my-mimir-distributed-minio
-              key: rootPassword
         - name: MINIO_PROMETHEUS_AUTH_TYPE
           value: public
+        image: quay.io/minio/minio@sha256:e34a99e9a4801c2e5b66d7b45d7987e9c65e33dfb9a23cb8211efb89a96edb27
+        imagePullPolicy: Always
+        name: minio
+        ports:
+        - containerPort: 9000
+          name: http
+        - containerPort: 9001
+          name: http-console
         resources:
           requests:
             cpu: 100m
             memory: 128Mi
+          limits:
+            cpu: 500m
+            memory: 512Mi
+        volumeMounts:
+        - mountPath: /tmp/credentials
+          name: minio-user
+          readOnly: true
+        - mountPath: /export
+          name: export
+        securityContext:
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          allowPrivilegeEscalation: false
+        readinessProbe:
+          httpGet:
+            path: /minio/health/ready
+            port: 9000
+          initialDelaySeconds: 10
+          periodSeconds: 10
+        livenessProbe:
+          httpGet:
+            path: /minio/health/live
+            port: 9000
+          initialDelaySeconds: 10
+          periodSeconds: 10
+      securityContext:
+        fsGroup: 1000
+        fsGroupChangePolicy: OnRootMismatch
+        runAsGroup: 1000
+        runAsUser: 10000
+        runAsNonRoot: true
+      serviceAccountName: minio-sa
+      automountServiceAccountToken: false
       volumes:
       - name: export
```

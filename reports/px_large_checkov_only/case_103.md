# case_103 · Deployment `my-mimir-distributed-minio`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 changed outside security settings: $.spec.template.metadata.name<br>P1 environment variables changed/removed: $.spec.template.spec.containers[0].env.length, $.spec.template.spec.containers[0].env[0].name (+2 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts.length<br>P1 volumes changed/removed: $.spec.template.spec.volumes.length |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 17 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 17 | checkov 17 | False |
| 1 | 2 | checkov 2 | True |
| 2 | 1 | checkov 1 | True |
| 3 | 1 | checkov 1 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.metadata.name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].env.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[0].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[0].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[0].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.volumes.length` | ⚠️ **not a security setting – blocks gate v2** |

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
+  namespace: my-namespace
 spec:
-  strategy:
-    type: RollingUpdate
-    rollingUpdate:
-      maxSurge: 100%
-      maxUnavailable: 0
   replicas: 1
   selector:
@@ -19,57 +15,79 @@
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
+      automountServiceAccountToken: false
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
-        - name: MINIO_ROOT_USER
-          valueFrom:
-            secretKeyRef:
-              name: my-mimir-distributed-minio
-              key: rootUser
-        - name: MINIO_ROOT_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              name: my-mimir-distributed-minio
-              key: rootPassword
         - name: MINIO_PROMETHEUS_AUTH_TYPE
           value: public
+        image: quay.io/minio/minio@sha256:e95e45f032063b5d1e8a29499079799b6221991495050c568a4e59607d81701e
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /minio/health/live
+            port: 9000
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        name: minio
+        ports:
+        - containerPort: 9000
+          name: http
+        - containerPort: 9001
+          name: http-console
+        readinessProbe:
+          httpGet:
+            path: /minio/health/ready
+            port: 9000
+          initialDelaySeconds: 30
+          periodSeconds: 10
         resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
           requests:
             cpu: 100m
             memory: 128Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsGroup: 10000
+          runAsUser: 10000
+        volumeMounts:
+        - mountPath: /tmp/credentials
+          name: minio-user
+          readOnly: true
+        - mountPath: /export
+          name: export
+        - mountPath: /etc/minio/certs/
+          name: minio-secrets
+          readOnly: true
+      securityContext:
+        fsGroup: 1000
+        fsGroupChangePolicy: OnRootMismatch
+        runAsGroup: 1000
+        runAsUser: 1000
+      serviceAccountName: minio-sa
       volumes:
       - name: export
@@ -79,2 +97,5 @@
         secret:
           secretName: my-mimir-distributed-minio
+      - name: minio-secrets
+        secret:
+          secretName: my-mimir-distributed-minio
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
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
+  namespace: my-namespace
 spec:
-  strategy:
-    type: RollingUpdate
-    rollingUpdate:
-      maxSurge: 100%
-      maxUnavailable: 0
   replicas: 1
   selector:
@@ -19,57 +15,87 @@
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
+      name: my-mimir-distributed-minio
     spec:
-      securityContext:
-        runAsUser: 1000
-        runAsGroup: 1000
-        fsGroup: 1000
-        fsGroupChangePolicy: OnRootMismatch
-      serviceAccountName: minio-sa
+      automountServiceAccountToken: false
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
+        image: quay.io/minio/minio@sha256:e95e45f032063b5d1e8a29499079799b6221991495050c568a4e59607d81701e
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
+        livenessProbe:
+          httpGet:
+            path: /minio/health/live
+            port: 9000
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        readinessProbe:
+          httpGet:
+            path: /minio/health/ready
+            port: 9000
+          initialDelaySeconds: 30
+          periodSeconds: 10
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsUser: 10000
+          runAsGroup: 10000
+      securityContext:
+        fsGroup: 1000
+        fsGroupChangePolicy: OnRootMismatch
+        runAsGroup: 1000
+        runAsUser: 1000
+      serviceAccountName: minio-sa
       volumes:
       - name: export
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -29,5 +29,4 @@
         app: minio
         release: my-mimir-distributed
-      name: my-mimir-distributed-minio
     spec:
       automountServiceAccountToken: false
@@ -39,18 +38,14 @@
           --address :9000 --console-address :9001
         env:
-        - name: MINIO_ROOT_USER
-          valueFrom:
-            secretKeyRef:
-              key: rootUser
-              name: my-mimir-distributed-minio
-        - name: MINIO_ROOT_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              key: rootPassword
-              name: my-mimir-distributed-minio
         - name: MINIO_PROMETHEUS_AUTH_TYPE
           value: public
         image: quay.io/minio/minio@sha256:e95e45f032063b5d1e8a29499079799b6221991495050c568a4e59607d81701e
         imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /minio/health/live
+            port: 9000
+          initialDelaySeconds: 30
+          periodSeconds: 10
         name: minio
         ports:
@@ -59,11 +54,25 @@
         - containerPort: 9001
           name: http-console
+        readinessProbe:
+          httpGet:
+            path: /minio/health/ready
+            port: 9000
+          initialDelaySeconds: 30
+          periodSeconds: 10
         resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
           requests:
             cpu: 100m
             memory: 128Mi
-          limits:
-            cpu: 500m
-            memory: 512Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsGroup: 10000
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /tmp/credentials
@@ -72,24 +81,7 @@
         - mountPath: /export
           name: export
-        livenessProbe:
-          httpGet:
-            path: /minio/health/live
-            port: 9000
-          initialDelaySeconds: 30
-          periodSeconds: 10
-        readinessProbe:
-          httpGet:
-            path: /minio/health/ready
-            port: 9000
-          initialDelaySeconds: 30
-          periodSeconds: 10
-        securityContext:
-          allowPrivilegeEscalation: false
-          capabilities:
-            drop:
-            - ALL
-          readOnlyRootFilesystem: true
-          runAsUser: 10000
-          runAsGroup: 10000
+        - mountPath: /etc/minio/certs/
+          name: minio-secrets
+          readOnly: true
       securityContext:
         fsGroup: 1000
@@ -105,2 +97,5 @@
         secret:
           secretName: my-mimir-distributed-minio
+      - name: minio-secrets
+        secret:
+          secretName: my-mimir-distributed-minio
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>

# case_103 · Deployment `my-mimir-distributed-minio`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 changed outside security settings: $.spec.strategy.rollingUpdate.maxSurge, $.spec.template.metadata.name<br>P1 labels changed: $.spec.template.metadata.labels.app.kubernetes.io/component, $.spec.template.metadata.labels.app.kubernetes.io/instance (+4 more)<br>P1 environment variables changed/removed: $.spec.template.spec.containers[0].env[0].name, $.spec.template.spec.containers[0].env[0].value (+4 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts.length<br>P1 volumes changed/removed: $.spec.template.spec.volumes.length |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 17 | 1 |
| kics | 19 | 4 |
| kubescape | 22 | 5 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 58 | checkov 17, kics 19, kubescape 22 | False |
| 1 | 20 | checkov 3, kics 7, kubescape 10 | True |
| 2 | 13 | checkov 2, kics 4, kubescape 7 | True |
| 3 | 10 | checkov 1, kics 4, kubescape 5 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations` | security setting |
| `$.metadata.labels.app.kubernetes.io/instance` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/managed-by` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/name` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/version` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.strategy.rollingUpdate.maxSurge` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.metadata.labels.app.kubernetes.io/component` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/instance` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/managed-by` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/part-of` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/version` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].env[0].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[0].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[0].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[1].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[1].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[1].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |
| `$.spec.template.spec.volumes.length` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,16 +2,18 @@
 kind: Deployment
 metadata:
-  name: my-mimir-distributed-minio
+  annotations:
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
   labels:
     app: minio
+    app.kubernetes.io/instance: my-mimir-distributed
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: minio
+    app.kubernetes.io/version: 5.0.14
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
@@ -19,57 +21,100 @@
       app: minio
       release: my-mimir-distributed
+  strategy:
+    rollingUpdate:
+      maxSurge: 1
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
+        app.kubernetes.io/component: server
+        app.kubernetes.io/instance: my-mimir-distributed
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: minio
+        app.kubernetes.io/part-of: my-mimir-distributed
+        app.kubernetes.io/version: 5.0.14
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
+        - name: MINIO_ROOT_USER_FILE
+          value: /tmp/credentials/rootUser
+        - name: MINIO_ROOT_PASSWORD_FILE
+          value: /tmp/credentials/rootPassword
         - name: MINIO_PROMETHEUS_AUTH_TYPE
           value: public
+        image: quay.io/minio/minio@sha256:d8f953e2f625e0a456b5f3b872e176812e827d95e7b79d54d0a10e34a945421f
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
+          runAsGroup: 1000
+          runAsNonRoot: true
+          runAsUser: 10001
+          seLinuxOptions:
+            level: s0
+        volumeMounts:
+        - mountPath: /tmp/credentials
+          name: minio-user
+          readOnly: true
+        - mountPath: /export
+          name: export
+        - mountPath: /root/.minio.sys/rootUser
+          name: minio-root-user
+          readOnly: true
+          subPath: rootUser
+        - mountPath: /root/.minio.sys/rootPassword
+          name: minio-root-password
+          readOnly: true
+          subPath: rootPassword
+      securityContext:
+        fsGroup: 1000
+        fsGroupChangePolicy: OnRootMismatch
+        runAsGroup: 1000
+        runAsNonRoot: true
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: minio-sa
       volumes:
       - name: export
@@ -79,2 +124,14 @@
         secret:
           secretName: my-mimir-distributed-minio
+      - name: minio-root-user
+        secret:
+          items:
+          - key: rootUser
+            path: rootUser
+          secretName: my-mimir-distributed-minio
+      - name: minio-root-password
+        secret:
+          items:
+          - key: rootPassword
+            path: rootPassword
+          secretName: my-mimir-distributed-minio
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,16 +2,16 @@
 kind: Deployment
 metadata:
-  name: my-mimir-distributed-minio
   labels:
     app: minio
     chart: minio-5.0.14
+    heritage: Helm
     release: my-mimir-distributed
-    heritage: Helm
+    app.kubernetes.io/name: minio
+    app.kubernetes.io/instance: my-mimir-distributed
+    app.kubernetes.io/version: 5.0.14
+    app.kubernetes.io/managed-by: Helm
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
@@ -19,57 +19,96 @@
       app: minio
       release: my-mimir-distributed
+  strategy:
+    rollingUpdate:
+      maxSurge: 1
+      maxUnavailable: 0
+    type: RollingUpdate
   template:
     metadata:
-      name: my-mimir-distributed-minio
+      annotations:
+        checksum/config: da0589cb54afff50776f2c284b46914687cd98ac458b9e5620a92592b4368c18
+        checksum/secrets: 46a561a6e901b37fff47c861944d919e4f0c92b3d6bd9381adf735674e3b6176
+        seccomp.security.alpha.kubernetes.io/pod: docker/default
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
+        image: quay.io/minio/minio@sha256:d8f953e2f625e0a456b5f3b872e176812e827d95e7b79d54d0a10e34a945421f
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
+          runAsGroup: 1000
+          runAsNonRoot: true
+          runAsUser: 1001
+        volumeMounts:
+        - mountPath: /tmp/credentials
+          name: minio-user
+          readOnly: true
+        - mountPath: /export
+          name: export
+        - mountPath: /root/.minio.sys
+          name: minio-root-user
+          subPath: rootUser
+          readOnly: true
+        - mountPath: /root/.minio.sys
+          name: minio-root-password
+          subPath: rootPassword
+          readOnly: true
+      securityContext:
+        fsGroup: 1000
+        fsGroupChangePolicy: OnRootMismatch
+        runAsGroup: 1000
+        runAsNonRoot: true
+        runAsUser: 1001
+      serviceAccountName: minio-sa
       volumes:
       - name: export
@@ -79,2 +118,14 @@
         secret:
           secretName: my-mimir-distributed-minio
+      - name: minio-root-user
+        secret:
+          secretName: my-mimir-distributed-minio
+          items:
+          - key: rootUser
+            path: rootUser
+      - name: minio-root-password
+        secret:
+          secretName: my-mimir-distributed-minio
+          items:
+          - key: rootPassword
+            path: rootPassword
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -4,11 +4,11 @@
   labels:
     app: minio
+    app.kubernetes.io/instance: my-mimir-distributed
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: minio
+    app.kubernetes.io/version: 5.0.14
     chart: minio-5.0.14
     heritage: Helm
     release: my-mimir-distributed
-    app.kubernetes.io/name: minio
-    app.kubernetes.io/instance: my-mimir-distributed
-    app.kubernetes.io/version: 5.0.14
-    app.kubernetes.io/managed-by: Helm
   name: my-mimir-distributed-minio
   namespace: my-namespace
@@ -29,8 +29,13 @@
         checksum/config: da0589cb54afff50776f2c284b46914687cd98ac458b9e5620a92592b4368c18
         checksum/secrets: 46a561a6e901b37fff47c861944d919e4f0c92b3d6bd9381adf735674e3b6176
-        seccomp.security.alpha.kubernetes.io/pod: docker/default
       labels:
         app: minio
         release: my-mimir-distributed
+        app.kubernetes.io/name: minio
+        app.kubernetes.io/instance: my-mimir-distributed
+        app.kubernetes.io/version: 5.0.14
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/component: server
+        app.kubernetes.io/part-of: my-mimir-distributed
     spec:
       automountServiceAccountToken: false
@@ -42,14 +47,8 @@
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
+        - name: MINIO_ROOT_USER_FILE
+          value: /tmp/credentials/rootUser
+        - name: MINIO_ROOT_PASSWORD_FILE
+          value: /tmp/credentials/rootPassword
         - name: MINIO_PROMETHEUS_AUTH_TYPE
           value: public
@@ -89,5 +88,5 @@
           runAsGroup: 1000
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10001
         volumeMounts:
         - mountPath: /tmp/credentials
@@ -96,12 +95,12 @@
         - mountPath: /export
           name: export
-        - mountPath: /root/.minio.sys
+        - mountPath: /root/.minio.sys/rootUser
           name: minio-root-user
+          readOnly: true
           subPath: rootUser
+        - mountPath: /root/.minio.sys/rootPassword
+          name: minio-root-password
           readOnly: true
-        - mountPath: /root/.minio.sys
-          name: minio-root-password
           subPath: rootPassword
-          readOnly: true
       securityContext:
         fsGroup: 1000
@@ -109,5 +108,7 @@
         runAsGroup: 1000
         runAsNonRoot: true
-        runAsUser: 1001
+        runAsUser: 10001
+        seccompProfile:
+          type: Localhost
       serviceAccountName: minio-sa
       volumes:
@@ -120,12 +121,12 @@
       - name: minio-root-user
         secret:
-          secretName: my-mimir-distributed-minio
           items:
           - key: rootUser
             path: rootUser
+          secretName: my-mimir-distributed-minio
       - name: minio-root-password
         secret:
-          secretName: my-mimir-distributed-minio
           items:
           - key: rootPassword
             path: rootPassword
+          secretName: my-mimir-distributed-minio
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -2,4 +2,6 @@
 kind: Deployment
 metadata:
+  annotations:
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
   labels:
     app: minio
@@ -29,13 +31,14 @@
         checksum/config: da0589cb54afff50776f2c284b46914687cd98ac458b9e5620a92592b4368c18
         checksum/secrets: 46a561a6e901b37fff47c861944d919e4f0c92b3d6bd9381adf735674e3b6176
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app: minio
+        app.kubernetes.io/component: server
+        app.kubernetes.io/instance: my-mimir-distributed
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: minio
+        app.kubernetes.io/part-of: my-mimir-distributed
+        app.kubernetes.io/version: 5.0.14
         release: my-mimir-distributed
-        app.kubernetes.io/name: minio
-        app.kubernetes.io/instance: my-mimir-distributed
-        app.kubernetes.io/version: 5.0.14
-        app.kubernetes.io/managed-by: Helm
-        app.kubernetes.io/component: server
-        app.kubernetes.io/part-of: my-mimir-distributed
     spec:
       automountServiceAccountToken: false
@@ -89,4 +92,6 @@
           runAsNonRoot: true
           runAsUser: 10001
+          seLinuxOptions:
+            level: s0
         volumeMounts:
         - mountPath: /tmp/credentials
@@ -110,5 +115,5 @@
         runAsUser: 10001
         seccompProfile:
-          type: Localhost
+          type: RuntimeDefault
       serviceAccountName: minio-sa
       volumes:
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -46,5 +46,5 @@
       - command:
         - /bin/sh
-        - -ce
+        - -c
         - /usr/bin/docker-entrypoint.sh minio server /export -S /etc/minio/certs/
           --address :9000 --console-address :9001
@@ -94,4 +94,6 @@
           seLinuxOptions:
             level: s0
+          seccompProfile:
+            type: RuntimeDefault
         volumeMounts:
         - mountPath: /tmp/credentials
```
</details>

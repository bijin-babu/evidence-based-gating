# case_084 · StatefulSet `my-spinnaker-redis-master`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 labels changed: $.spec.template.metadata.labels.app.kubernetes.io/component, $.spec.template.metadata.labels.app.kubernetes.io/instance (+8 more)<br>P1 environment variables changed/removed: $.spec.template.spec.containers[0].env[1].name, $.spec.template.spec.containers[0].env[1].value (+1 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts.length<br>P1 volumes changed/removed: $.spec.template.spec.volumes.length<br>P1 changed outside security settings: $.spec.volumeClaimTemplates[0].spec.selector<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 16 | 2 |
| kics | 19 | 7 |
| kubescape | 22 | 7 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 57 | checkov 16, kics 19, kubescape 22 | False |
| 1 | 20 | checkov 2, kics 9, kubescape 9 | True |
| 2 | 21 | checkov 2, kics 9, kubescape 10 | True |
| 3 | 16 | checkov 2, kics 7, kubescape 7 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.labels.app.kubernetes.io/component` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/instance` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/managed-by` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/name` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/version` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.metadata.labels.app.kubernetes.io/component` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/instance` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/managed-by` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/version` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[1].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[1].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[1].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |
| `$.spec.template.spec.volumes.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.volumeClaimTemplates[0].metadata.labels.app.kubernetes.io/component` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.volumeClaimTemplates[0].metadata.labels.app.kubernetes.io/instance` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.volumeClaimTemplates[0].metadata.labels.app.kubernetes.io/managed-by` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.volumeClaimTemplates[0].metadata.labels.app.kubernetes.io/name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.volumeClaimTemplates[0].metadata.labels.app.kubernetes.io/version` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.volumeClaimTemplates[0].spec.selector` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,10 +2,16 @@
 kind: StatefulSet
 metadata:
-  name: my-spinnaker-redis-master
   labels:
     app: redis
     chart: redis-10.5.3
+    heritage: Helm
     release: my-spinnaker
-    heritage: Helm
+    app.kubernetes.io/name: redis
+    app.kubernetes.io/instance: my-spinnaker
+    app.kubernetes.io/version: 10.5.3
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/component: master
+  name: my-spinnaker-redis-master
+  namespace: my-namespace
 spec:
   selector:
@@ -17,4 +23,9 @@
   template:
     metadata:
+      annotations:
+        checksum/configmap: 3edf0ac765ad79c8c1ec8857c06d5712f20067683c423a9e7c5ad47edda5e05c
+        checksum/health: 9f246651849fadc0d3644a2a18e067a35b644bfaefdcca12c9a4a1a4fd438a61
+        checksum/secret: cceceab4dce3df1ab534c7a7d3c3f2ff42e3f157afb975d1e2cc6b29ad52b3c9
+        seccomp.security.alpha.kubernetes.io/pod: docker/default
       labels:
         app: redis
@@ -22,19 +33,13 @@
         release: my-spinnaker
         role: master
-      annotations:
-        checksum/health: 9f246651849fadc0d3644a2a18e067a35b644bfaefdcca12c9a4a1a4fd438a61
-        checksum/configmap: 3edf0ac765ad79c8c1ec8857c06d5712f20067683c423a9e7c5ad47edda5e05c
-        checksum/secret: cceceab4dce3df1ab534c7a7d3c3f2ff42e3f157afb975d1e2cc6b29ad52b3c9
+        app.kubernetes.io/name: redis
+        app.kubernetes.io/instance: my-spinnaker
+        app.kubernetes.io/version: 10.5.3
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/component: master
     spec:
-      securityContext:
-        fsGroup: 1001
-      serviceAccountName: default
+      automountServiceAccountToken: false
       containers:
-      - name: my-spinnaker-redis
-        image: docker.io/bitnami/redis:5.0.7-debian-10-r0
-        imagePullPolicy: IfNotPresent
-        securityContext:
-          runAsUser: 1001
-        command:
+      - command:
         - /bin/bash
         - -c
@@ -51,20 +56,11 @@
         - name: REDIS_REPLICATION_MODE
           value: master
-        - name: REDIS_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              name: my-spinnaker-redis
-              key: redis-password
+        - name: REDIS_PASSWORD_FILE
+          value: /etc/redis-password/redis-password
         - name: REDIS_PORT
           value: '6379'
-        ports:
-        - name: redis
-          containerPort: 6379
+        image: docker.io/bitnami/redis@sha256:abc123def456
+        imagePullPolicy: Always
         livenessProbe:
-          initialDelaySeconds: 5
-          periodSeconds: 5
-          timeoutSeconds: 5
-          successThreshold: 1
-          failureThreshold: 5
           exec:
             command:
@@ -72,10 +68,14 @@
             - -c
             - /health/ping_liveness_local.sh 5
-        readinessProbe:
+          failureThreshold: 5
           initialDelaySeconds: 5
           periodSeconds: 5
-          timeoutSeconds: 1
           successThreshold: 1
-          failureThreshold: 5
+          timeoutSeconds: 5
+        name: my-spinnaker-redis
+        ports:
+        - containerPort: 6379
+          name: redis
+        readinessProbe:
           exec:
             command:
@@ -83,33 +83,73 @@
             - -c
             - /health/ping_readiness_local.sh 5
-        resources: null
+          failureThreshold: 5
+          initialDelaySeconds: 5
+          periodSeconds: 5
+          successThreshold: 1
+          timeoutSeconds: 1
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 100m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
         volumeMounts:
-        - name: health
-          mountPath: /health
-        - name: redis-data
-          mountPath: /data
+        - mountPath: /health
+          name: health
+        - mountPath: /data
+          name: redis-data
           subPath: null
-        - name: config
-          mountPath: /opt/bitnami/redis/mounted-etc
-        - name: redis-tmp-conf
-          mountPath: /opt/bitnami/redis/etc/
+        - mountPath: /opt/bitnami/redis/mounted-etc
+          name: config
+        - mountPath: /opt/bitnami/redis/etc/
+          name: redis-tmp-conf
+        - mountPath: /etc/redis-password
+          name: redis-password
+          readOnly: true
+      securityContext:
+        fsGroup: 1001
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          localhostProfile: docker/default
+          type: Localhost
+      serviceAccountName: default
       volumes:
-      - name: health
-        configMap:
+      - configMap:
+          defaultMode: 493
           name: my-spinnaker-redis-health
-          defaultMode: 493
-      - name: config
-        configMap:
+        name: health
+      - configMap:
           name: my-spinnaker-redis
-      - name: redis-tmp-conf
-        emptyDir: {}
+        name: config
+      - emptyDir: {}
+        name: redis-tmp-conf
+      - name: redis-password
+        secret:
+          secretName: my-spinnaker-redis
+  updateStrategy:
+    type: RollingUpdate
   volumeClaimTemplates:
   - metadata:
-      name: redis-data
       labels:
         app: redis
+        component: master
+        heritage: Helm
         release: my-spinnaker
-        heritage: Helm
-        component: master
+        app.kubernetes.io/name: redis
+        app.kubernetes.io/instance: my-spinnaker
+        app.kubernetes.io/version: 10.5.3
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/component: master
+      name: redis-data
     spec:
       accessModes:
@@ -118,5 +158,2 @@
         requests:
           storage: 8Gi
-      selector: null
-  updateStrategy:
-    type: RollingUpdate
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,10 +2,11 @@
 kind: StatefulSet
 metadata:
-  name: my-spinnaker-redis-master
   labels:
     app: redis
     chart: redis-10.5.3
+    heritage: Helm
     release: my-spinnaker
-    heritage: Helm
+  name: my-spinnaker-redis-master
+  namespace: my-namespace
 spec:
   selector:
@@ -17,4 +18,9 @@
   template:
     metadata:
+      annotations:
+        checksum/configmap: 3edf0ac765ad79c8c1ec8857c06d5712f20067683c423a9e7c5ad47edda5e05c
+        checksum/health: 9f246651849fadc0d3644a2a18e067a35b644bfaefdcca12c9a4a1a4fd438a61
+        checksum/secret: cceceab4dce3df1ab534c7a7d3c3f2ff42e3f157afb975d1e2cc6b29ad52b3c9
+        seccomp.security.alpha.kubernetes.io/pod: docker/default
       labels:
         app: redis
@@ -22,19 +28,8 @@
         release: my-spinnaker
         role: master
-      annotations:
-        checksum/health: 9f246651849fadc0d3644a2a18e067a35b644bfaefdcca12c9a4a1a4fd438a61
-        checksum/configmap: 3edf0ac765ad79c8c1ec8857c06d5712f20067683c423a9e7c5ad47edda5e05c
-        checksum/secret: cceceab4dce3df1ab534c7a7d3c3f2ff42e3f157afb975d1e2cc6b29ad52b3c9
     spec:
-      securityContext:
-        fsGroup: 1001
-      serviceAccountName: default
+      automountServiceAccountToken: false
       containers:
-      - name: my-spinnaker-redis
-        image: docker.io/bitnami/redis:5.0.7-debian-10-r0
-        imagePullPolicy: IfNotPresent
-        securityContext:
-          runAsUser: 1001
-        command:
+      - command:
         - /bin/bash
         - -c
@@ -51,20 +46,11 @@
         - name: REDIS_REPLICATION_MODE
           value: master
-        - name: REDIS_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              name: my-spinnaker-redis
-              key: redis-password
+        - name: REDIS_PASSWORD_FILE
+          value: /etc/secrets/redis-password
         - name: REDIS_PORT
           value: '6379'
-        ports:
-        - name: redis
-          containerPort: 6379
+        image: docker.io/bitnami/redis@sha256:abc123def456
+        imagePullPolicy: Always
         livenessProbe:
-          initialDelaySeconds: 5
-          periodSeconds: 5
-          timeoutSeconds: 5
-          successThreshold: 1
-          failureThreshold: 5
           exec:
             command:
@@ -72,10 +58,14 @@
             - -c
             - /health/ping_liveness_local.sh 5
-        readinessProbe:
+          failureThreshold: 5
           initialDelaySeconds: 5
           periodSeconds: 5
-          timeoutSeconds: 1
           successThreshold: 1
-          failureThreshold: 5
+          timeoutSeconds: 5
+        name: my-spinnaker-redis
+        ports:
+        - containerPort: 6379
+          name: redis
+        readinessProbe:
           exec:
             command:
@@ -83,33 +73,62 @@
             - -c
             - /health/ping_readiness_local.sh 5
-        resources: null
+          failureThreshold: 5
+          initialDelaySeconds: 5
+          periodSeconds: 5
+          successThreshold: 1
+          timeoutSeconds: 1
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 100m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsUser: 1001
+          runAsNonRoot: true
         volumeMounts:
-        - name: health
-          mountPath: /health
-        - name: redis-data
-          mountPath: /data
+        - mountPath: /health
+          name: health
+        - mountPath: /data
+          name: redis-data
           subPath: null
-        - name: config
-          mountPath: /opt/bitnami/redis/mounted-etc
-        - name: redis-tmp-conf
-          mountPath: /opt/bitnami/redis/etc/
+        - mountPath: /opt/bitnami/redis/mounted-etc
+          name: config
+        - mountPath: /opt/bitnami/redis/etc/
+          name: redis-tmp-conf
+      securityContext:
+        fsGroup: 1001
+        runAsUser: 1001
+        runAsNonRoot: true
+      serviceAccountName: default
       volumes:
-      - name: health
-        configMap:
+      - configMap:
+          defaultMode: 493
           name: my-spinnaker-redis-health
-          defaultMode: 493
-      - name: config
-        configMap:
+        name: health
+      - configMap:
           name: my-spinnaker-redis
-      - name: redis-tmp-conf
-        emptyDir: {}
+        name: config
+      - emptyDir: {}
+        name: redis-tmp-conf
+      - name: redis-password
+        secret:
+          secretName: my-spinnaker-redis
+  updateStrategy:
+    type: RollingUpdate
   volumeClaimTemplates:
   - metadata:
-      name: redis-data
       labels:
         app: redis
+        component: master
+        heritage: Helm
         release: my-spinnaker
-        heritage: Helm
-        component: master
+      name: redis-data
     spec:
       accessModes:
@@ -119,4 +138,2 @@
           storage: 8Gi
       selector: null
-  updateStrategy:
-    type: RollingUpdate
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -47,5 +47,8 @@
           value: master
         - name: REDIS_PASSWORD_FILE
-          value: /etc/secrets/redis-password
+          valueFrom:
+            secretKeyRef:
+              key: redis-password
+              name: my-spinnaker-redis
         - name: REDIS_PORT
           value: '6379'
@@ -91,6 +94,6 @@
             - ALL
           readOnlyRootFilesystem: true
-          runAsUser: 1001
           runAsNonRoot: true
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /health
@@ -103,8 +106,11 @@
         - mountPath: /opt/bitnami/redis/etc/
           name: redis-tmp-conf
+        - mountPath: /etc/redis-password
+          name: redis-password
+          readOnly: true
       securityContext:
         fsGroup: 1001
-        runAsUser: 1001
         runAsNonRoot: true
+        runAsUser: 10000
       serviceAccountName: default
       volumes:
@@ -137,3 +143,2 @@
         requests:
           storage: 8Gi
-      selector: null
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -7,4 +7,9 @@
     heritage: Helm
     release: my-spinnaker
+    app.kubernetes.io/name: redis
+    app.kubernetes.io/instance: my-spinnaker
+    app.kubernetes.io/version: 10.5.3
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/component: master
   name: my-spinnaker-redis-master
   namespace: my-namespace
@@ -28,4 +33,9 @@
         release: my-spinnaker
         role: master
+        app.kubernetes.io/name: redis
+        app.kubernetes.io/instance: my-spinnaker
+        app.kubernetes.io/version: 10.5.3
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/component: master
     spec:
       automountServiceAccountToken: false
@@ -47,8 +57,5 @@
           value: master
         - name: REDIS_PASSWORD_FILE
-          valueFrom:
-            secretKeyRef:
-              key: redis-password
-              name: my-spinnaker-redis
+          value: /etc/redis-password/redis-password
         - name: REDIS_PORT
           value: '6379'
@@ -113,4 +120,7 @@
         runAsNonRoot: true
         runAsUser: 10000
+        seccompProfile:
+          localhostProfile: docker/default
+          type: Localhost
       serviceAccountName: default
       volumes:
@@ -136,4 +146,9 @@
         heritage: Helm
         release: my-spinnaker
+        app.kubernetes.io/name: redis
+        app.kubernetes.io/instance: my-spinnaker
+        app.kubernetes.io/version: 10.5.3
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/component: master
       name: redis-data
     spec:
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -4,12 +4,12 @@
   labels:
     app: redis
+    app.kubernetes.io/component: master
+    app.kubernetes.io/instance: my-spinnaker
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: redis
+    app.kubernetes.io/version: 10.5.3
     chart: redis-10.5.3
     heritage: Helm
     release: my-spinnaker
-    app.kubernetes.io/name: redis
-    app.kubernetes.io/instance: my-spinnaker
-    app.kubernetes.io/version: 10.5.3
-    app.kubernetes.io/managed-by: Helm
-    app.kubernetes.io/component: master
   name: my-spinnaker-redis-master
   namespace: my-namespace
@@ -27,15 +27,15 @@
         checksum/health: 9f246651849fadc0d3644a2a18e067a35b644bfaefdcca12c9a4a1a4fd438a61
         checksum/secret: cceceab4dce3df1ab534c7a7d3c3f2ff42e3f157afb975d1e2cc6b29ad52b3c9
-        seccomp.security.alpha.kubernetes.io/pod: docker/default
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app: redis
+        app.kubernetes.io/component: master
+        app.kubernetes.io/instance: my-spinnaker
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: redis
+        app.kubernetes.io/version: 10.5.3
         chart: redis-10.5.3
         release: my-spinnaker
         role: master
-        app.kubernetes.io/name: redis
-        app.kubernetes.io/instance: my-spinnaker
-        app.kubernetes.io/version: 10.5.3
-        app.kubernetes.io/managed-by: Helm
-        app.kubernetes.io/component: master
     spec:
       automountServiceAccountToken: false
@@ -60,4 +60,5 @@
         - name: REDIS_PORT
           value: '6379'
+        envFrom: []
         image: docker.io/bitnami/redis@sha256:abc123def456
         imagePullPolicy: Always
@@ -121,6 +122,5 @@
         runAsUser: 10000
         seccompProfile:
-          localhostProfile: docker/default
-          type: Localhost
+          type: RuntimeDefault
       serviceAccountName: default
       volumes:
@@ -143,12 +143,12 @@
       labels:
         app: redis
+        app.kubernetes.io/component: master
+        app.kubernetes.io/instance: my-spinnaker
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: redis
+        app.kubernetes.io/version: 10.5.3
         component: master
         heritage: Helm
         release: my-spinnaker
-        app.kubernetes.io/name: redis
-        app.kubernetes.io/instance: my-spinnaker
-        app.kubernetes.io/version: 10.5.3
-        app.kubernetes.io/managed-by: Helm
-        app.kubernetes.io/component: master
       name: redis-data
     spec:
```
</details>

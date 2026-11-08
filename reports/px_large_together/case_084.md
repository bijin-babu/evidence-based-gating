# case_084 · StatefulSet `my-spinnaker-redis-master`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 environment variables changed/removed: $.spec.template.spec.containers[0].env[1].name, $.spec.template.spec.containers[0].env[1].value (+1 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts.length<br>P1 volumes changed/removed: $.spec.template.spec.volumes.length<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 16 | 1 |
| kics | 19 | 7 |
| kubescape | 22 | 7 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 57 | checkov 16, kics 19, kubescape 22 | False |
| 1 | 17 | checkov 2, kics 8, kubescape 7 | True |
| 2 | 15 | checkov 1, kics 7, kubescape 7 | True |
| 3 | 15 | checkov 1, kics 7, kubescape 7 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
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
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |
| `$.spec.template.spec.volumes.length` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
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
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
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
+        image: docker.io/bitnami/redis@sha256:d64d3505b0d64433ef89c657c07a6b11e803b2db18a7181c2e0835b6b264b29f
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
@@ -83,33 +73,65 @@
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
+          runAsUser: 10001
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
+        - mountPath: /etc/secrets/redis-password
+          name: redis-password
+          subPath: redis-password
+      securityContext:
+        fsGroup: 1001
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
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
@@ -119,4 +141,2 @@
           storage: 8Gi
       selector: null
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
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app: redis
@@ -22,19 +28,7 @@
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
@@ -51,20 +45,11 @@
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
+        image: docker.io/bitnami/redis@sha256:d64d3505b0d64433ef89c657c07a6b11e803b2db18a7181c2e0835b6b264b29f
+        imagePullPolicy: Always
         livenessProbe:
-          initialDelaySeconds: 5
-          periodSeconds: 5
-          timeoutSeconds: 5
-          successThreshold: 1
-          failureThreshold: 5
           exec:
             command:
@@ -72,10 +57,14 @@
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
@@ -83,33 +72,66 @@
             - -c
             - /health/ping_readiness_local.sh 5
-        resources: null
+          failureThreshold: 5
+          initialDelaySeconds: 5
+          periodSeconds: 5
+          successThreshold: 1
+          timeoutSeconds: 1
+        resources:
+          requests:
+            cpu: 100m
+            memory: 256Mi
+          limits:
+            cpu: 500m
+            memory: 512Mi
+        securityContext:
+          runAsUser: 1001
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          allowPrivilegeEscalation: false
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
+        - mountPath: /etc/secrets/redis-password
+          name: redis-password
+          subPath: redis-password
+      securityContext:
+        fsGroup: 1001
+        runAsUser: 1001
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: default
+      automountServiceAccountToken: false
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
@@ -119,4 +141,2 @@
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
@@ -29,4 +29,5 @@
         role: master
     spec:
+      automountServiceAccountToken: false
       containers:
       - command:
@@ -78,17 +79,17 @@
           timeoutSeconds: 1
         resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
           requests:
             cpu: 100m
             memory: 256Mi
-          limits:
-            cpu: 500m
-            memory: 512Mi
         securityContext:
-          runAsUser: 1001
+          allowPrivilegeEscalation: false
           capabilities:
             drop:
             - ALL
           readOnlyRootFilesystem: true
-          allowPrivilegeEscalation: false
+          runAsUser: 10001
         volumeMounts:
         - mountPath: /health
@@ -106,9 +107,8 @@
       securityContext:
         fsGroup: 1001
-        runAsUser: 1001
+        runAsUser: 10001
         seccompProfile:
           type: RuntimeDefault
       serviceAccountName: default
-      automountServiceAccountToken: false
       volumes:
       - configMap:
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>

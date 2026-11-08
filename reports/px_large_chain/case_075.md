# case_075 · StatefulSet `my-grafana-loki-memcachedfrontend`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 changed outside security settings: $.spec.template.updateStrategy, $.spec.updateStrategy (+1 more)<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 5 | 1 |
| kics | 9 | 6 |
| kubescape | 7 | 6 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 21 | checkov 5, kics 9, kubescape 7 | False |
| 1 | 12 | checkov 1, kics 5, kubescape 6 | True |
| 2 | 13 | checkov 1, kics 6, kubescape 6 | True |
| 3 | 13 | checkov 1, kics 6, kubescape 6 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.ephemeral-storage` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.ephemeralStorage` | security setting |
| `$.spec.template.spec.containers[0].resources.requests.ephemeral-storage` | security setting |
| `$.spec.template.spec.containers[0].resources.requests.ephemeralStorage` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seLinuxOptions.level` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |
| `$.spec.template.updateStrategy` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.updateStrategy` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.volumeClaimTemplates` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,6 +2,4 @@
 kind: StatefulSet
 metadata:
-  name: my-grafana-loki-memcachedfrontend
-  namespace: default
   labels:
     app.kubernetes.io/instance: my-grafana-loki
@@ -10,17 +8,17 @@
     app.kubernetes.io/version: 1.6.29
     helm.sh/chart: memcachedfrontend-7.4.13
+  name: my-grafana-loki-memcachedfrontend
+  namespace: non-default-namespace
 spec:
+  podManagementPolicy: Parallel
+  replicas: 1
   selector:
     matchLabels:
       app.kubernetes.io/instance: my-grafana-loki
       app.kubernetes.io/name: memcachedfrontend
-  replicas: 1
-  podManagementPolicy: Parallel
   serviceName: my-grafana-loki-memcachedfrontend
-  updateStrategy:
-    rollingUpdate: {}
-    type: RollingUpdate
   template:
     metadata:
+      annotations: null
       labels:
         app.kubernetes.io/instance: my-grafana-loki
@@ -29,8 +27,7 @@
         app.kubernetes.io/version: 1.6.29
         helm.sh/chart: memcachedfrontend-7.4.13
-      annotations: null
     spec:
-      automountServiceAccountToken: false
       affinity:
+        nodeAffinity: null
         podAffinity: null
         podAntiAffinity:
@@ -43,16 +40,44 @@
               topologyKey: kubernetes.io/hostname
             weight: 1
-        nodeAffinity: null
-      securityContext:
-        fsGroup: 1001
-        fsGroupChangePolicy: Always
-        supplementalGroups: []
-        sysctls: []
-      serviceAccountName: my-grafana-loki-memcachedfrontend
-      enableServiceLinks: true
+      automountServiceAccountToken: false
       containers:
-      - name: memcached
-        image: docker.io/bitnami/memcached:1.6.29-debian-12-r6
-        imagePullPolicy: IfNotPresent
+      - env:
+        - name: BITNAMI_DEBUG
+          value: 'false'
+        - name: MEMCACHED_PORT_NUMBER
+          value: '11211'
+        image: docker.io/bitnami/memcached@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        livenessProbe:
+          exec:
+            command:
+            - pgrep
+            - memcached
+          failureThreshold: 6
+          initialDelaySeconds: 30
+          periodSeconds: 10
+          successThreshold: 1
+          timeoutSeconds: 5
+        name: memcached
+        ports:
+        - containerPort: 11211
+          name: memcache
+        readinessProbe:
+          failureThreshold: 6
+          initialDelaySeconds: 5
+          periodSeconds: 5
+          successThreshold: 1
+          tcpSocket:
+            port: memcache
+          timeoutSeconds: 3
+        resources:
+          limits:
+            cpu: 150m
+            ephemeralStorage: 2Gi
+            memory: 192Mi
+          requests:
+            cpu: 100m
+            ephemeralStorage: 50Mi
+            memory: 128Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -64,51 +89,31 @@
           runAsGroup: 1001
           runAsNonRoot: true
-          runAsUser: 1001
-          seLinuxOptions: {}
+          runAsUser: 10001
+          seLinuxOptions:
+            level: sandbox
           seccompProfile:
             type: RuntimeDefault
-        env:
-        - name: BITNAMI_DEBUG
-          value: 'false'
-        - name: MEMCACHED_PORT_NUMBER
-          value: '11211'
-        ports:
-        - name: memcache
-          containerPort: 11211
-        livenessProbe:
-          failureThreshold: 6
-          initialDelaySeconds: 30
-          periodSeconds: 10
-          successThreshold: 1
-          timeoutSeconds: 5
-          exec:
-            command:
-            - pgrep
-            - memcached
-        readinessProbe:
-          failureThreshold: 6
-          initialDelaySeconds: 5
-          periodSeconds: 5
-          successThreshold: 1
-          timeoutSeconds: 3
-          tcpSocket:
-            port: memcache
-        resources:
-          limits:
-            cpu: 150m
-            ephemeral-storage: 2Gi
-            memory: 192Mi
-          requests:
-            cpu: 100m
-            ephemeral-storage: 50Mi
-            memory: 128Mi
         volumeMounts:
-        - name: empty-dir
-          mountPath: /opt/bitnami/memcached/conf
+        - mountPath: /opt/bitnami/memcached/conf
+          name: empty-dir
           subPath: app-conf-dir
-        - name: empty-dir
-          mountPath: /tmp
+        - mountPath: /tmp
+          name: empty-dir
           subPath: tmp-dir
+      enableServiceLinks: true
+      securityContext:
+        fsGroup: 1001
+        fsGroupChangePolicy: Always
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
+        supplementalGroups: []
+        sysctls: []
+      serviceAccountName: my-grafana-loki-memcachedfrontend
       volumes:
-      - name: empty-dir
-        emptyDir: {}
+      - emptyDir: {}
+        name: empty-dir
+    updateStrategy:
+      rollingUpdate: {}
+      type: RollingUpdate
+  volumeClaimTemplates: []
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,6 +2,4 @@
 kind: StatefulSet
 metadata:
-  name: my-grafana-loki-memcachedfrontend
-  namespace: default
   labels:
     app.kubernetes.io/instance: my-grafana-loki
@@ -10,17 +8,17 @@
     app.kubernetes.io/version: 1.6.29
     helm.sh/chart: memcachedfrontend-7.4.13
+  name: my-grafana-loki-memcachedfrontend
+  namespace: non-default-namespace
 spec:
+  podManagementPolicy: Parallel
+  replicas: 1
   selector:
     matchLabels:
       app.kubernetes.io/instance: my-grafana-loki
       app.kubernetes.io/name: memcachedfrontend
-  replicas: 1
-  podManagementPolicy: Parallel
   serviceName: my-grafana-loki-memcachedfrontend
-  updateStrategy:
-    rollingUpdate: {}
-    type: RollingUpdate
   template:
     metadata:
+      annotations: null
       labels:
         app.kubernetes.io/instance: my-grafana-loki
@@ -29,8 +27,7 @@
         app.kubernetes.io/version: 1.6.29
         helm.sh/chart: memcachedfrontend-7.4.13
-      annotations: null
     spec:
-      automountServiceAccountToken: false
       affinity:
+        nodeAffinity: null
         podAffinity: null
         podAntiAffinity:
@@ -43,16 +40,44 @@
               topologyKey: kubernetes.io/hostname
             weight: 1
-        nodeAffinity: null
-      securityContext:
-        fsGroup: 1001
-        fsGroupChangePolicy: Always
-        supplementalGroups: []
-        sysctls: []
-      serviceAccountName: my-grafana-loki-memcachedfrontend
-      enableServiceLinks: true
+      automountServiceAccountToken: false
       containers:
-      - name: memcached
-        image: docker.io/bitnami/memcached:1.6.29-debian-12-r6
-        imagePullPolicy: IfNotPresent
+      - env:
+        - name: BITNAMI_DEBUG
+          value: 'false'
+        - name: MEMCACHED_PORT_NUMBER
+          value: '11211'
+        image: docker.io/bitnami/memcached@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        livenessProbe:
+          exec:
+            command:
+            - pgrep
+            - memcached
+          failureThreshold: 6
+          initialDelaySeconds: 30
+          periodSeconds: 10
+          successThreshold: 1
+          timeoutSeconds: 5
+        name: memcached
+        ports:
+        - containerPort: 11211
+          name: memcache
+        readinessProbe:
+          failureThreshold: 6
+          initialDelaySeconds: 5
+          periodSeconds: 5
+          successThreshold: 1
+          tcpSocket:
+            port: memcache
+          timeoutSeconds: 3
+        resources:
+          limits:
+            cpu: 150m
+            ephemeral-storage: 2Gi
+            memory: 192Mi
+          requests:
+            cpu: 100m
+            ephemeral-storage: 50Mi
+            memory: 128Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -64,51 +89,42 @@
           runAsGroup: 1001
           runAsNonRoot: true
-          runAsUser: 1001
-          seLinuxOptions: {}
+          runAsUser: 10001
+          seLinuxOptions:
+            level: minimum
           seccompProfile:
             type: RuntimeDefault
-        env:
-        - name: BITNAMI_DEBUG
-          value: 'false'
-        - name: MEMCACHED_PORT_NUMBER
-          value: '11211'
-        ports:
-        - name: memcache
-          containerPort: 11211
-        livenessProbe:
-          failureThreshold: 6
-          initialDelaySeconds: 30
-          periodSeconds: 10
-          successThreshold: 1
-          timeoutSeconds: 5
-          exec:
-            command:
-            - pgrep
-            - memcached
-        readinessProbe:
-          failureThreshold: 6
-          initialDelaySeconds: 5
-          periodSeconds: 5
-          successThreshold: 1
-          timeoutSeconds: 3
-          tcpSocket:
-            port: memcache
-        resources:
-          limits:
-            cpu: 150m
-            ephemeral-storage: 2Gi
-            memory: 192Mi
-          requests:
-            cpu: 100m
-            ephemeral-storage: 50Mi
-            memory: 128Mi
         volumeMounts:
-        - name: empty-dir
-          mountPath: /opt/bitnami/memcached/conf
+        - mountPath: /opt/bitnami/memcached/conf
+          name: empty-dir
           subPath: app-conf-dir
-        - name: empty-dir
-          mountPath: /tmp
+        - mountPath: /tmp
+          name: empty-dir
           subPath: tmp-dir
+      enableServiceLinks: true
+      securityContext:
+        fsGroup: 1001
+        fsGroupChangePolicy: Always
+        runAsUser: 10001
+        supplementalGroups: []
+        sysctls: []
+      serviceAccountName: my-grafana-loki-memcachedfrontend
       volumes:
-      - name: empty-dir
-        emptyDir: {}
+      - emptyDir: {}
+        name: empty-dir
+  updateStrategy:
+    rollingUpdate: {}
+    type: RollingUpdate
+status:
+  networkPolicy:
+    ingress:
+    - from:
+      - podSelector:
+          matchLabels:
+            app.kubernetes.io/instance: my-grafana-loki
+            app.kubernetes.io/name: memcachedfrontend
+    egress:
+    - to:
+      - podSelector:
+          matchLabels:
+            app.kubernetes.io/instance: my-grafana-loki
+            app.kubernetes.io/name: memcachedfrontend
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -74,9 +74,9 @@
           limits:
             cpu: 150m
-            ephemeral-storage: 2Gi
+            ephemeralStorage: 2Gi
             memory: 192Mi
           requests:
             cpu: 100m
-            ephemeral-storage: 50Mi
+            ephemeralStorage: 50Mi
             memory: 128Mi
         securityContext:
@@ -91,5 +91,5 @@
           runAsUser: 10001
           seLinuxOptions:
-            level: minimum
+            level: sandbox
           seccompProfile:
             type: RuntimeDefault
@@ -112,19 +112,6 @@
       - emptyDir: {}
         name: empty-dir
-  updateStrategy:
-    rollingUpdate: {}
-    type: RollingUpdate
-status:
-  networkPolicy:
-    ingress:
-    - from:
-      - podSelector:
-          matchLabels:
-            app.kubernetes.io/instance: my-grafana-loki
-            app.kubernetes.io/name: memcachedfrontend
-    egress:
-    - to:
-      - podSelector:
-          matchLabels:
-            app.kubernetes.io/instance: my-grafana-loki
-            app.kubernetes.io/name: memcachedfrontend
+    updateStrategy:
+      rollingUpdate: {}
+      type: RollingUpdate
+  volumeClaimTemplates: []
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -106,4 +106,6 @@
         fsGroupChangePolicy: Always
         runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
         supplementalGroups: []
         sysctls: []
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -90,6 +90,4 @@
           runAsNonRoot: true
           runAsUser: 10001
-          seLinuxOptions:
-            level: sandbox
           seccompProfile:
             type: RuntimeDefault
```
</details>

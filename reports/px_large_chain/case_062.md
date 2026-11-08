# case_062 · StatefulSet `my-zookeeper`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 changed outside security settings: $.spec.template.spec.affinity.nodeAffinity, $.spec.template.spec.affinity.podAffinity<br>P1 environment variables changed/removed: $.spec.template.spec.containers[0].env[14].value<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 containers added/removed: $.spec.template.spec.initContainers |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 5 | 1 |
| kics | 10 | 5 |
| kubescape | 7 | 6 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 22 | checkov 5, kics 10, kubescape 7 | False |
| 1 | 12 | checkov 1, kics 5, kubescape 6 | True |
| 2 | 12 | checkov 1, kics 5, kubescape 6 | True |
| 3 | 12 | checkov 1, kics 5, kubescape 6 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.affinity.nodeAffinity` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.affinity.podAffinity` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[14].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.initContainers` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,7 +2,6 @@
 kind: StatefulSet
 metadata:
-  name: my-zookeeper
-  namespace: default
   labels:
+    app.kubernetes.io/component: zookeeper
     app.kubernetes.io/instance: my-zookeeper
     app.kubernetes.io/managed-by: Helm
@@ -10,23 +9,23 @@
     app.kubernetes.io/version: 3.9.2
     helm.sh/chart: zookeeper-13.4.12
-    app.kubernetes.io/component: zookeeper
     role: zookeeper
+  name: my-zookeeper
+  namespace: my-namespace
 spec:
+  podManagementPolicy: Parallel
   replicas: 1
   revisionHistoryLimit: 10
-  podManagementPolicy: Parallel
   selector:
     matchLabels:
+      app.kubernetes.io/component: zookeeper
       app.kubernetes.io/instance: my-zookeeper
       app.kubernetes.io/name: zookeeper
-      app.kubernetes.io/component: zookeeper
   serviceName: my-zookeeper-headless
-  updateStrategy:
-    rollingUpdate: {}
-    type: RollingUpdate
   template:
     metadata:
-      annotations: null
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/zookeeper: runtime/default
       labels:
+        app.kubernetes.io/component: zookeeper
         app.kubernetes.io/instance: my-zookeeper
         app.kubernetes.io/managed-by: Helm
@@ -34,11 +33,6 @@
         app.kubernetes.io/version: 3.9.2
         helm.sh/chart: zookeeper-13.4.12
-        app.kubernetes.io/component: zookeeper
     spec:
-      enableServiceLinks: true
-      serviceAccountName: my-zookeeper
-      automountServiceAccountToken: false
       affinity:
-        podAffinity: null
         podAntiAffinity:
           preferredDuringSchedulingIgnoredDuringExecution:
@@ -46,44 +40,13 @@
               labelSelector:
                 matchLabels:
+                  app.kubernetes.io/component: zookeeper
                   app.kubernetes.io/instance: my-zookeeper
                   app.kubernetes.io/name: zookeeper
-                  app.kubernetes.io/component: zookeeper
               topologyKey: kubernetes.io/hostname
             weight: 1
-        nodeAffinity: null
-      securityContext:
-        fsGroup: 1001
-        fsGroupChangePolicy: Always
-        supplementalGroups: []
-        sysctls: []
-      initContainers: null
+      automountServiceAccountToken: false
       containers:
-      - name: zookeeper
-        image: docker.io/bitnami/zookeeper:3.9.2-debian-12-r12
-        imagePullPolicy: IfNotPresent
-        securityContext:
-          allowPrivilegeEscalation: false
-          capabilities:
-            drop:
-            - ALL
-          privileged: false
-          readOnlyRootFilesystem: true
-          runAsGroup: 1001
-          runAsNonRoot: true
-          runAsUser: 1001
-          seLinuxOptions: {}
-          seccompProfile:
-            type: RuntimeDefault
-        command:
+      - command:
         - /scripts/setup.sh
-        resources:
-          limits:
-            cpu: 375m
-            ephemeral-storage: 2Gi
-            memory: 384Mi
-          requests:
-            cpu: 250m
-            ephemeral-storage: 50Mi
-            memory: 256Mi
         env:
         - name: BITNAMI_DEBUG
@@ -116,5 +79,5 @@
           value: '40000'
         - name: ZOO_SERVERS
-          value: my-zookeeper-0.my-zookeeper-headless.default.svc.cluster.local:2888:3888::1
+          value: my-zookeeper-0.my-zookeeper-headless.my-namespace.svc.cluster.local:2888:3888::1
         - name: ZOO_ENABLE_AUTH
           value: 'no'
@@ -134,10 +97,12 @@
         - name: ZOO_ADMIN_SERVER_PORT_NUMBER
           value: '8080'
-        ports:
-        - name: client
-          containerPort: 2181
-        - name: http-admin
-          containerPort: 8080
+        image: docker.io/bitnami/zookeeper:3.9.2-debian-12-r12@sha256:<image-digest>
+        imagePullPolicy: Always
         livenessProbe:
+          exec:
+            command:
+            - /bin/bash
+            - -ec
+            - ZOO_HC_TIMEOUT=3 /opt/bitnami/scripts/zookeeper/healthcheck.sh
           failureThreshold: 6
           initialDelaySeconds: 30
@@ -145,10 +110,16 @@
           successThreshold: 1
           timeoutSeconds: 5
+        name: zookeeper
+        ports:
+        - containerPort: 2181
+          name: client
+        - containerPort: 8080
+          name: http-admin
+        readinessProbe:
           exec:
             command:
             - /bin/bash
             - -ec
-            - ZOO_HC_TIMEOUT=3 /opt/bitnami/scripts/zookeeper/healthcheck.sh
-        readinessProbe:
+            - ZOO_HC_TIMEOUT=2 /opt/bitnami/scripts/zookeeper/healthcheck.sh
           failureThreshold: 6
           initialDelaySeconds: 5
@@ -156,31 +127,59 @@
           successThreshold: 1
           timeoutSeconds: 5
-          exec:
-            command:
-            - /bin/bash
-            - -ec
-            - ZOO_HC_TIMEOUT=2 /opt/bitnami/scripts/zookeeper/healthcheck.sh
+        resources:
+          limits:
+            cpu: 375m
+            ephemeral-storage: 2Gi
+            memory: 384Mi
+          requests:
+            cpu: 250m
+            ephemeral-storage: 50Mi
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          privileged: false
+          readOnlyRootFilesystem: true
+          runAsGroup: 1001
+          runAsNonRoot: true
+          runAsUser: 10001
+          seLinuxOptions: {}
+          seccompProfile:
+            type: RuntimeDefault
         volumeMounts:
-        - name: empty-dir
-          mountPath: /tmp
+        - mountPath: /tmp
+          name: empty-dir
           subPath: tmp-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/zookeeper/conf
+        - mountPath: /opt/bitnami/zookeeper/conf
+          name: empty-dir
           subPath: app-conf-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/zookeeper/logs
+        - mountPath: /opt/bitnami/zookeeper/logs
+          name: empty-dir
           subPath: app-logs-dir
-        - name: scripts
-          mountPath: /scripts/setup.sh
+        - mountPath: /scripts/setup.sh
+          name: scripts
           subPath: setup.sh
-        - name: data
-          mountPath: /bitnami/zookeeper
+        - mountPath: /bitnami/zookeeper
+          name: data
+      enableServiceLinks: true
+      securityContext:
+        fsGroup: 1001
+        fsGroupChangePolicy: Always
+        runAsUser: 10001
+        supplementalGroups: []
+        sysctls: []
+      serviceAccountName: my-zookeeper
       volumes:
-      - name: empty-dir
-        emptyDir: {}
-      - name: scripts
-        configMap:
+      - emptyDir: {}
+        name: empty-dir
+      - configMap:
+          defaultMode: 493
           name: my-zookeeper-scripts
-          defaultMode: 493
+        name: scripts
+  updateStrategy:
+    rollingUpdate: {}
+    type: RollingUpdate
   volumeClaimTemplates:
   - apiVersion: v1
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,7 +2,6 @@
 kind: StatefulSet
 metadata:
-  name: my-zookeeper
-  namespace: default
   labels:
+    app.kubernetes.io/component: zookeeper
     app.kubernetes.io/instance: my-zookeeper
     app.kubernetes.io/managed-by: Helm
@@ -10,23 +9,23 @@
     app.kubernetes.io/version: 3.9.2
     helm.sh/chart: zookeeper-13.4.12
-    app.kubernetes.io/component: zookeeper
     role: zookeeper
+  name: my-zookeeper
+  namespace: my-namespace
 spec:
+  podManagementPolicy: Parallel
   replicas: 1
   revisionHistoryLimit: 10
-  podManagementPolicy: Parallel
   selector:
     matchLabels:
+      app.kubernetes.io/component: zookeeper
       app.kubernetes.io/instance: my-zookeeper
       app.kubernetes.io/name: zookeeper
-      app.kubernetes.io/component: zookeeper
   serviceName: my-zookeeper-headless
-  updateStrategy:
-    rollingUpdate: {}
-    type: RollingUpdate
   template:
     metadata:
-      annotations: null
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/zookeeper: runtime/default
       labels:
+        app.kubernetes.io/component: zookeeper
         app.kubernetes.io/instance: my-zookeeper
         app.kubernetes.io/managed-by: Helm
@@ -34,11 +33,6 @@
         app.kubernetes.io/version: 3.9.2
         helm.sh/chart: zookeeper-13.4.12
-        app.kubernetes.io/component: zookeeper
     spec:
-      enableServiceLinks: true
-      serviceAccountName: my-zookeeper
-      automountServiceAccountToken: false
       affinity:
-        podAffinity: null
         podAntiAffinity:
           preferredDuringSchedulingIgnoredDuringExecution:
@@ -46,44 +40,13 @@
               labelSelector:
                 matchLabels:
+                  app.kubernetes.io/component: zookeeper
                   app.kubernetes.io/instance: my-zookeeper
                   app.kubernetes.io/name: zookeeper
-                  app.kubernetes.io/component: zookeeper
               topologyKey: kubernetes.io/hostname
             weight: 1
-        nodeAffinity: null
-      securityContext:
-        fsGroup: 1001
-        fsGroupChangePolicy: Always
-        supplementalGroups: []
-        sysctls: []
-      initContainers: null
+      automountServiceAccountToken: false
       containers:
-      - name: zookeeper
-        image: docker.io/bitnami/zookeeper:3.9.2-debian-12-r12
-        imagePullPolicy: IfNotPresent
-        securityContext:
-          allowPrivilegeEscalation: false
-          capabilities:
-            drop:
-            - ALL
-          privileged: false
-          readOnlyRootFilesystem: true
-          runAsGroup: 1001
-          runAsNonRoot: true
-          runAsUser: 1001
-          seLinuxOptions: {}
-          seccompProfile:
-            type: RuntimeDefault
-        command:
+      - command:
         - /scripts/setup.sh
-        resources:
-          limits:
-            cpu: 375m
-            ephemeral-storage: 2Gi
-            memory: 384Mi
-          requests:
-            cpu: 250m
-            ephemeral-storage: 50Mi
-            memory: 256Mi
         env:
         - name: BITNAMI_DEBUG
@@ -134,10 +97,12 @@
         - name: ZOO_ADMIN_SERVER_PORT_NUMBER
           value: '8080'
-        ports:
-        - name: client
-          containerPort: 2181
-        - name: http-admin
-          containerPort: 8080
+        image: docker.io/bitnami/zookeeper:3.9.2-debian-12-r12@sha256:<image-digest>
+        imagePullPolicy: Always
         livenessProbe:
+          exec:
+            command:
+            - /bin/bash
+            - -ec
+            - ZOO_HC_TIMEOUT=3 /opt/bitnami/scripts/zookeeper/healthcheck.sh
           failureThreshold: 6
           initialDelaySeconds: 30
@@ -145,10 +110,16 @@
           successThreshold: 1
           timeoutSeconds: 5
+        name: zookeeper
+        ports:
+        - containerPort: 2181
+          name: client
+        - containerPort: 8080
+          name: http-admin
+        readinessProbe:
           exec:
             command:
             - /bin/bash
             - -ec
-            - ZOO_HC_TIMEOUT=3 /opt/bitnami/scripts/zookeeper/healthcheck.sh
-        readinessProbe:
+            - ZOO_HC_TIMEOUT=2 /opt/bitnami/scripts/zookeeper/healthcheck.sh
           failureThreshold: 6
           initialDelaySeconds: 5
@@ -156,31 +127,59 @@
           successThreshold: 1
           timeoutSeconds: 5
-          exec:
-            command:
-            - /bin/bash
-            - -ec
-            - ZOO_HC_TIMEOUT=2 /opt/bitnami/scripts/zookeeper/healthcheck.sh
+        resources:
+          limits:
+            cpu: 375m
+            ephemeral-storage: 2Gi
+            memory: 384Mi
+          requests:
+            cpu: 250m
+            ephemeral-storage: 50Mi
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          privileged: false
+          readOnlyRootFilesystem: true
+          runAsGroup: 1001
+          runAsNonRoot: true
+          runAsUser: 10001
+          seLinuxOptions: {}
+          seccompProfile:
+            type: RuntimeDefault
         volumeMounts:
-        - name: empty-dir
-          mountPath: /tmp
+        - mountPath: /tmp
+          name: empty-dir
           subPath: tmp-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/zookeeper/conf
+        - mountPath: /opt/bitnami/zookeeper/conf
+          name: empty-dir
           subPath: app-conf-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/zookeeper/logs
+        - mountPath: /opt/bitnami/zookeeper/logs
+          name: empty-dir
           subPath: app-logs-dir
-        - name: scripts
-          mountPath: /scripts/setup.sh
+        - mountPath: /scripts/setup.sh
+          name: scripts
           subPath: setup.sh
-        - name: data
-          mountPath: /bitnami/zookeeper
+        - mountPath: /bitnami/zookeeper
+          name: data
+      enableServiceLinks: true
+      securityContext:
+        fsGroup: 1001
+        fsGroupChangePolicy: Always
+        runAsUser: 10001
+        supplementalGroups: []
+        sysctls: []
+      serviceAccountName: my-zookeeper
       volumes:
-      - name: empty-dir
-        emptyDir: {}
-      - name: scripts
-        configMap:
+      - emptyDir: {}
+        name: empty-dir
+      - configMap:
+          defaultMode: 493
           name: my-zookeeper-scripts
-          defaultMode: 493
+        name: scripts
+  updateStrategy:
+    rollingUpdate: {}
+    type: RollingUpdate
   volumeClaimTemplates:
   - apiVersion: v1
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -79,5 +79,5 @@
           value: '40000'
         - name: ZOO_SERVERS
-          value: my-zookeeper-0.my-zookeeper-headless.default.svc.cluster.local:2888:3888::1
+          value: my-zookeeper-0.my-zookeeper-headless.my-namespace.svc.cluster.local:2888:3888::1
         - name: ZOO_ENABLE_AUTH
           value: 'no'
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>

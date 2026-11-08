# case_062 · StatefulSet `my-zookeeper`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.fsGroup` | security setting |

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
@@ -10,23 +9,22 @@
     app.kubernetes.io/version: 3.9.2
     helm.sh/chart: zookeeper-13.4.12
-    app.kubernetes.io/component: zookeeper
     role: zookeeper
+  name: my-zookeeper
+  namespace: custom-namespace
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
       annotations: null
       labels:
+        app.kubernetes.io/component: zookeeper
         app.kubernetes.io/instance: my-zookeeper
         app.kubernetes.io/managed-by: Helm
@@ -34,10 +32,7 @@
         app.kubernetes.io/version: 3.9.2
         helm.sh/chart: zookeeper-13.4.12
-        app.kubernetes.io/component: zookeeper
     spec:
-      enableServiceLinks: true
-      serviceAccountName: my-zookeeper
-      automountServiceAccountToken: false
       affinity:
+        nodeAffinity: null
         podAffinity: null
         podAntiAffinity:
@@ -46,44 +41,13 @@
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
@@ -134,10 +98,12 @@
         - name: ZOO_ADMIN_SERVER_PORT_NUMBER
           value: '8080'
-        ports:
-        - name: client
-          containerPort: 2181
-        - name: http-admin
-          containerPort: 8080
+        image: docker.io/bitnami/zookeeper@sha256:abcd1234efgh5678ijkl9012mnop3456qrst7890uvwx6789yz01abc2def3gh45
+        imagePullPolicy: Always
         livenessProbe:
+          exec:
+            command:
+            - /bin/bash
+            - -ec
+            - ZOO_HC_TIMEOUT=3 /opt/bitnami/scripts/zookeeper/healthcheck.sh
           failureThreshold: 6
           initialDelaySeconds: 30
@@ -145,10 +111,16 @@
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
@@ -156,31 +128,59 @@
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
+          runAsGroup: 10001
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
+      initContainers: null
+      securityContext:
+        fsGroup: 10001
+        fsGroupChangePolicy: Always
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

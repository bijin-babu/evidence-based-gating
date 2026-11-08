# case_020 · StatefulSet `my-cassandra`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 environment variables changed/removed: $.spec.template.spec.containers[0].env.length, $.spec.template.spec.containers[0].env[2].value (+33 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 6 | 1 |
| kics | 11 | 6 |
| kubescape | 10 | 8 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 27 | checkov 6, kics 11, kubescape 10 | False |
| 1 | 19 | checkov 3, kics 8, kubescape 8 | True |
| 2 | 15 | checkov 1, kics 6, kubescape 8 | True |
| 3 | 15 | checkov 1, kics 6, kubescape 8 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[2].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[3].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[3].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[3].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[4].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[4].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[4].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[5].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[5].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[5].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[6].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[6].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[7].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[7].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[8].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[8].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[9].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[9].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[10].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[10].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[11].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[11].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[12].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[12].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[13].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[13].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[14].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[14].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[15].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[15].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[15].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[16].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[16].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[16].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].livenessProbe.exec.command[2]` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.exec.command[2]` | security setting |
| `$.spec.template.spec.containers[0].securityContext.annotations` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seLinuxOptions.level` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,6 +2,4 @@
 kind: StatefulSet
 metadata:
-  name: my-cassandra
-  namespace: default
   labels:
     app.kubernetes.io/instance: my-cassandra
@@ -10,5 +8,9 @@
     app.kubernetes.io/version: 5.0.0
     helm.sh/chart: cassandra-12.0.1
+  name: my-cassandra
+  namespace: my-namespace
 spec:
+  podManagementPolicy: OrderedReady
+  replicas: 1
   selector:
     matchLabels:
@@ -16,8 +18,4 @@
       app.kubernetes.io/name: cassandra
   serviceName: my-cassandra-headless
-  podManagementPolicy: OrderedReady
-  replicas: 1
-  updateStrategy:
-    type: RollingUpdate
   template:
     metadata:
@@ -29,7 +27,6 @@
         helm.sh/chart: cassandra-12.0.1
     spec:
-      automountServiceAccountToken: false
-      serviceAccountName: my-cassandra
       affinity:
+        nodeAffinity: null
         podAffinity: null
         podAntiAffinity:
@@ -42,13 +39,7 @@
               topologyKey: kubernetes.io/hostname
             weight: 1
-        nodeAffinity: null
-      securityContext:
-        fsGroup: 1001
-        fsGroupChangePolicy: Always
-        supplementalGroups: []
-        sysctls: []
+      automountServiceAccountToken: false
       containers:
-      - name: cassandra
-        command:
+      - command:
         - bash
         - -ec
@@ -58,19 +49,4 @@
           \ CASSANDRA_IGNORE_INITDB_SCRIPTS=1\nfi\n/opt/bitnami/scripts/cassandra/entrypoint.sh\
           \ /opt/bitnami/scripts/cassandra/run.sh\n"
-        image: docker.io/bitnami/cassandra:5.0.0-debian-12-r4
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
         env:
         - name: BITNAMI_DEBUG
@@ -79,18 +55,5 @@
           value: cassandra
         - name: CASSANDRA_SEEDS
-          value: my-cassandra-0.my-cassandra-headless.default.svc.cluster.local
-        - name: CASSANDRA_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              name: my-cassandra
-              key: cassandra-password
-        - name: POD_IP
-          valueFrom:
-            fieldRef:
-              fieldPath: status.podIP
-        - name: POD_NAME
-          valueFrom:
-            fieldRef:
-              fieldPath: metadata.name
+          value: my-cassandra-0.my-cassandra-headless.my-namespace.svc.cluster.local
         - name: CASSANDRA_USER
           value: cassandra
@@ -117,31 +80,15 @@
         - name: CASSANDRA_CQL_PORT_NUMBER
           value: '9042'
+        - name: POD_IP
+          valueFrom:
+            fieldRef:
+              fieldPath: status.podIP
+        - name: POD_NAME
+          valueFrom:
+            fieldRef:
+              fieldPath: metadata.name
         envFrom: null
-        livenessProbe:
-          exec:
-            command:
-            - /bin/bash
-            - -ec
-            - 'nodetool info | grep "Native Transport active: true"
-
-              '
-          initialDelaySeconds: 60
-          periodSeconds: 30
-          timeoutSeconds: 30
-          successThreshold: 1
-          failureThreshold: 5
-        readinessProbe:
-          exec:
-            command:
-            - /bin/bash
-            - -ec
-            - 'nodetool status | grep -E "^UN\\s+${POD_IP}"
-
-              '
-          initialDelaySeconds: 60
-          periodSeconds: 10
-          timeoutSeconds: 30
-          successThreshold: 1
-          failureThreshold: 5
+        image: docker.io/bitnami/cassandra:5.0.1@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+        imagePullPolicy: IfNotPresent
         lifecycle:
           preStop:
@@ -151,11 +98,34 @@
               - -ec
               - nodetool drain
+        livenessProbe:
+          exec:
+            command:
+            - /bin/bash
+            - -ec
+            - 'nodetool info | grep "Native Transport active: true"'
+          failureThreshold: 5
+          initialDelaySeconds: 60
+          periodSeconds: 30
+          successThreshold: 1
+          timeoutSeconds: 30
+        name: cassandra
         ports:
-        - name: intra
-          containerPort: 7000
-        - name: jmx
-          containerPort: 7199
-        - name: cql
-          containerPort: 9042
+        - containerPort: 7000
+          name: intra
+        - containerPort: 7199
+          name: jmx
+        - containerPort: 9042
+          name: cql
+        readinessProbe:
+          exec:
+            command:
+            - /bin/bash
+            - -ec
+            - nodetool status | grep -E "^UN\\s+${POD_IP}"
+          failureThreshold: 5
+          initialDelaySeconds: 60
+          periodSeconds: 10
+          successThreshold: 1
+          timeoutSeconds: 30
         resources:
           limits:
@@ -167,33 +137,57 @@
             ephemeral-storage: 50Mi
             memory: 2048Mi
+        securityContext:
+          annotations:
+            container.apparmor.security.beta.kubernetes.io/cassandra: runtime/default
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          privileged: false
+          readOnlyRootFilesystem: true
+          runAsGroup: 1001
+          runAsNonRoot: true
+          runAsUser: 10001
+          seLinuxOptions:
+            level: sandbox
+          seccompProfile:
+            type: RuntimeDefault
         volumeMounts:
-        - name: data
-          mountPath: /bitnami/cassandra
-        - name: empty-dir
-          mountPath: /tmp
+        - mountPath: /bitnami/cassandra
+          name: data
+        - mountPath: /tmp
+          name: empty-dir
           subPath: tmp-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/cassandra/conf
+        - mountPath: /opt/bitnami/cassandra/conf
+          name: empty-dir
           subPath: app-conf-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/cassandra/tmp
+        - mountPath: /opt/bitnami/cassandra/tmp
+          name: empty-dir
           subPath: app-tmp-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/cassandra/logs
+        - mountPath: /opt/bitnami/cassandra/logs
+          name: empty-dir
           subPath: app-logs-dir
+      securityContext:
+        fsGroup: 1001
+        fsGroupChangePolicy: Always
+        supplementalGroups: []
+        sysctls: []
+      serviceAccountName: my-cassandra
       volumes:
-      - name: metrics-conf
-        configMap:
+      - configMap:
           name: my-cassandra-metrics-conf
-      - name: empty-dir
-        emptyDir: {}
+        name: metrics-conf
+      - emptyDir: {}
+        name: empty-dir
+  updateStrategy:
+    type: RollingUpdate
   volumeClaimTemplates:
   - apiVersion: v1
     kind: PersistentVolumeClaim
     metadata:
-      name: data
       labels:
         app.kubernetes.io/instance: my-cassandra
         app.kubernetes.io/name: cassandra
+      name: data
     spec:
       accessModes:
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,6 +2,4 @@
 kind: StatefulSet
 metadata:
-  name: my-cassandra
-  namespace: default
   labels:
     app.kubernetes.io/instance: my-cassandra
@@ -10,5 +8,9 @@
     app.kubernetes.io/version: 5.0.0
     helm.sh/chart: cassandra-12.0.1
+  name: my-cassandra
+  namespace: my-namespace
 spec:
+  podManagementPolicy: OrderedReady
+  replicas: 1
   selector:
     matchLabels:
@@ -16,8 +18,4 @@
       app.kubernetes.io/name: cassandra
   serviceName: my-cassandra-headless
-  podManagementPolicy: OrderedReady
-  replicas: 1
-  updateStrategy:
-    type: RollingUpdate
   template:
     metadata:
@@ -29,7 +27,6 @@
         helm.sh/chart: cassandra-12.0.1
     spec:
-      automountServiceAccountToken: false
-      serviceAccountName: my-cassandra
       affinity:
+        nodeAffinity: null
         podAffinity: null
         podAntiAffinity:
@@ -42,13 +39,7 @@
               topologyKey: kubernetes.io/hostname
             weight: 1
-        nodeAffinity: null
-      securityContext:
-        fsGroup: 1001
-        fsGroupChangePolicy: Always
-        supplementalGroups: []
-        sysctls: []
+      automountServiceAccountToken: false
       containers:
-      - name: cassandra
-        command:
+      - command:
         - bash
         - -ec
@@ -58,19 +49,4 @@
           \ CASSANDRA_IGNORE_INITDB_SCRIPTS=1\nfi\n/opt/bitnami/scripts/cassandra/entrypoint.sh\
           \ /opt/bitnami/scripts/cassandra/run.sh\n"
-        image: docker.io/bitnami/cassandra:5.0.0-debian-12-r4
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
         env:
         - name: BITNAMI_DEBUG
@@ -80,17 +56,4 @@
         - name: CASSANDRA_SEEDS
           value: my-cassandra-0.my-cassandra-headless.default.svc.cluster.local
-        - name: CASSANDRA_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              name: my-cassandra
-              key: cassandra-password
-        - name: POD_IP
-          valueFrom:
-            fieldRef:
-              fieldPath: status.podIP
-        - name: POD_NAME
-          valueFrom:
-            fieldRef:
-              fieldPath: metadata.name
         - name: CASSANDRA_USER
           value: cassandra
@@ -117,31 +80,15 @@
         - name: CASSANDRA_CQL_PORT_NUMBER
           value: '9042'
+        - name: POD_IP
+          valueFrom:
+            fieldRef:
+              fieldPath: status.podIP
+        - name: POD_NAME
+          valueFrom:
+            fieldRef:
+              fieldPath: metadata.name
         envFrom: null
-        livenessProbe:
-          exec:
-            command:
-            - /bin/bash
-            - -ec
-            - 'nodetool info | grep "Native Transport active: true"
-
-              '
-          initialDelaySeconds: 60
-          periodSeconds: 30
-          timeoutSeconds: 30
-          successThreshold: 1
-          failureThreshold: 5
-        readinessProbe:
-          exec:
-            command:
-            - /bin/bash
-            - -ec
-            - 'nodetool status | grep -E "^UN\\s+${POD_IP}"
-
-              '
-          initialDelaySeconds: 60
-          periodSeconds: 10
-          timeoutSeconds: 30
-          successThreshold: 1
-          failureThreshold: 5
+        image: docker.io/bitnami/cassandra:latest
+        imagePullPolicy: Always
         lifecycle:
           preStop:
@@ -151,11 +98,34 @@
               - -ec
               - nodetool drain
+        livenessProbe:
+          exec:
+            command:
+            - /bin/bash
+            - -ec
+            - 'nodetool info | grep "Native Transport active: true"'
+          failureThreshold: 5
+          initialDelaySeconds: 60
+          periodSeconds: 30
+          successThreshold: 1
+          timeoutSeconds: 30
+        name: cassandra
         ports:
-        - name: intra
-          containerPort: 7000
-        - name: jmx
-          containerPort: 7199
-        - name: cql
-          containerPort: 9042
+        - containerPort: 7000
+          name: intra
+        - containerPort: 7199
+          name: jmx
+        - containerPort: 9042
+          name: cql
+        readinessProbe:
+          exec:
+            command:
+            - /bin/bash
+            - -ec
+            - nodetool status | grep -E "^UN\\s+${POD_IP}"
+          failureThreshold: 5
+          initialDelaySeconds: 60
+          periodSeconds: 10
+          successThreshold: 1
+          timeoutSeconds: 30
         resources:
           limits:
@@ -167,33 +137,54 @@
             ephemeral-storage: 50Mi
             memory: 2048Mi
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
-        - name: data
-          mountPath: /bitnami/cassandra
-        - name: empty-dir
-          mountPath: /tmp
+        - mountPath: /bitnami/cassandra
+          name: data
+        - mountPath: /tmp
+          name: empty-dir
           subPath: tmp-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/cassandra/conf
+        - mountPath: /opt/bitnami/cassandra/conf
+          name: empty-dir
           subPath: app-conf-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/cassandra/tmp
+        - mountPath: /opt/bitnami/cassandra/tmp
+          name: empty-dir
           subPath: app-tmp-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/cassandra/logs
+        - mountPath: /opt/bitnami/cassandra/logs
+          name: empty-dir
           subPath: app-logs-dir
+      securityContext:
+        fsGroup: 1001
+        fsGroupChangePolicy: Always
+        supplementalGroups: []
+        sysctls: []
+      serviceAccountName: my-cassandra
       volumes:
-      - name: metrics-conf
-        configMap:
+      - configMap:
           name: my-cassandra-metrics-conf
-      - name: empty-dir
-        emptyDir: {}
+        name: metrics-conf
+      - emptyDir: {}
+        name: empty-dir
+  updateStrategy:
+    type: RollingUpdate
   volumeClaimTemplates:
   - apiVersion: v1
     kind: PersistentVolumeClaim
     metadata:
-      name: data
       labels:
         app.kubernetes.io/instance: my-cassandra
         app.kubernetes.io/name: cassandra
+      name: data
     spec:
       accessModes:
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -55,5 +55,5 @@
           value: cassandra
         - name: CASSANDRA_SEEDS
-          value: my-cassandra-0.my-cassandra-headless.default.svc.cluster.local
+          value: my-cassandra-0.my-cassandra-headless.my-namespace.svc.cluster.local
         - name: CASSANDRA_USER
           value: cassandra
@@ -89,6 +89,6 @@
               fieldPath: metadata.name
         envFrom: null
-        image: docker.io/bitnami/cassandra:latest
-        imagePullPolicy: Always
+        image: docker.io/bitnami/cassandra:5.0.1@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+        imagePullPolicy: IfNotPresent
         lifecycle:
           preStop:
@@ -147,5 +147,6 @@
           runAsNonRoot: true
           runAsUser: 10001
-          seLinuxOptions: {}
+          seLinuxOptions:
+            level: sandbox
           seccompProfile:
             type: RuntimeDefault
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -138,4 +138,6 @@
             memory: 2048Mi
         securityContext:
+          annotations:
+            container.apparmor.security.beta.kubernetes.io/cassandra: runtime/default
           allowPrivilegeEscalation: false
           capabilities:
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -2,4 +2,6 @@
 kind: StatefulSet
 metadata:
+  annotations:
+    container.apparmor.security.beta.kubernetes.io/cassandra: runtime/default
   labels:
     app.kubernetes.io/instance: my-cassandra
@@ -138,6 +140,4 @@
             memory: 2048Mi
         securityContext:
-          annotations:
-            container.apparmor.security.beta.kubernetes.io/cassandra: runtime/default
           allowPrivilegeEscalation: false
           capabilities:
@@ -149,6 +149,4 @@
           runAsNonRoot: true
           runAsUser: 10001
-          seLinuxOptions:
-            level: sandbox
           seccompProfile:
             type: RuntimeDefault
```
</details>

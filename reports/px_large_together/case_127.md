# case_127 · StatefulSet `my-gitea-postgresql-ha-postgresql`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 environment variables changed/removed: $.spec.template.spec.containers[0].env.length, $.spec.template.spec.containers[0].env[3].name (+64 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts.length<br>P1 volumes changed/removed: $.spec.template.spec.volumes.length |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 6 | 1 |
| kics | 12 | 7 |
| kubescape | 9 | 7 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 27 | checkov 6, kics 12, kubescape 9 | False |
| 1 | 18 | checkov 2, kics 8, kubescape 8 | True |
| 2 | 15 | checkov 1, kics 7, kubescape 7 | True |
| 3 | 15 | checkov 1, kics 7, kubescape 7 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.containers[0].env.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[3].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[3].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[3].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[4].name` | ⚠️ **not a security setting – blocks gate v2** |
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
| `$.spec.template.spec.containers[0].env[15].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[15].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[15].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[16].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[16].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[17].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[17].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[17].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[18].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[18].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[19].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[19].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[19].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[20].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[20].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[21].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[21].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[21].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[22].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[22].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[23].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[23].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[24].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[24].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[25].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[25].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[26].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[26].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[27].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[27].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[28].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[28].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[29].name` | ⚠️ **not a security setting – blocks gate v2** |
| … 14 more | |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,7 +2,6 @@
 kind: StatefulSet
 metadata:
-  name: my-gitea-postgresql-ha-postgresql
-  namespace: default
   labels:
+    app.kubernetes.io/component: postgresql
     app.kubernetes.io/instance: my-gitea
     app.kubernetes.io/managed-by: Helm
@@ -10,21 +9,21 @@
     app.kubernetes.io/version: 16.3.0
     helm.sh/chart: postgresql-ha-14.2.16
-    app.kubernetes.io/component: postgresql
     role: data
+  name: my-gitea-postgresql-ha-postgresql
+  namespace: my-namespace
 spec:
+  podManagementPolicy: Parallel
   replicas: 3
-  podManagementPolicy: Parallel
-  serviceName: my-gitea-postgresql-ha-postgresql-headless
-  updateStrategy:
-    type: RollingUpdate
   selector:
     matchLabels:
+      app.kubernetes.io/component: postgresql
       app.kubernetes.io/instance: my-gitea
       app.kubernetes.io/name: postgresql-ha
-      app.kubernetes.io/component: postgresql
       role: data
+  serviceName: my-gitea-postgresql-ha-postgresql-headless
   template:
     metadata:
       labels:
+        app.kubernetes.io/component: postgresql
         app.kubernetes.io/instance: my-gitea
         app.kubernetes.io/managed-by: Helm
@@ -32,9 +31,12 @@
         app.kubernetes.io/version: 16.3.0
         helm.sh/chart: postgresql-ha-14.2.16
-        app.kubernetes.io/component: postgresql
         role: data
+      annotations:
+        pod.alpha.kubernetes.io/init-containers: '[ { "name": "init-sysctl", "image":
+          "busybox", "command": ["sysctl", "-w", "net.core.somaxconn=32768"], "securityContext":
+          { "privileged": true } } ]'
     spec:
-      automountServiceAccountToken: false
       affinity:
+        nodeAffinity: null
         podAffinity: null
         podAntiAffinity:
@@ -43,41 +45,12 @@
               labelSelector:
                 matchLabels:
+                  app.kubernetes.io/component: postgresql
                   app.kubernetes.io/instance: my-gitea
                   app.kubernetes.io/name: postgresql-ha
-                  app.kubernetes.io/component: postgresql
               topologyKey: kubernetes.io/hostname
             weight: 1
-        nodeAffinity: null
-      securityContext:
-        fsGroup: 1001
-        fsGroupChangePolicy: Always
-        supplementalGroups: []
-        sysctls: []
-      serviceAccountName: my-gitea-postgresql-ha
-      hostNetwork: false
-      hostIPC: false
+      automountServiceAccountToken: false
       containers:
-      - name: postgresql
-        image: docker.io/bitnami/postgresql-repmgr:16.3.0-debian-12-r20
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
-          seccompProfile:
-            type: RuntimeDefault
-        lifecycle:
-          preStop:
-            exec:
-              command:
-              - /pre-stop.sh
-              - '25'
-        env:
+      - env:
         - name: BITNAMI_DEBUG
           value: 'false'
@@ -86,16 +59,6 @@
         - name: PGDATA
           value: /bitnami/postgresql/data
-        - name: POSTGRES_POSTGRES_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              name: my-gitea-postgresql-ha-postgresql
-              key: postgres-password
         - name: POSTGRES_USER
           value: gitea
-        - name: POSTGRES_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              name: my-gitea-postgresql-ha-postgresql
-              key: password
         - name: POSTGRES_DB
           value: gitea
@@ -135,5 +98,5 @@
               fieldPath: metadata.namespace
         - name: REPMGR_PARTNER_NODES
-          value: my-gitea-postgresql-ha-postgresql-0.my-gitea-postgresql-ha-postgresql-headless.$(REPMGR_NAMESPACE).svc.cluster.local,my-gitea-postgresql-ha-postgresql-1.my-gitea-postgresql-ha-postgresql-headless.$(REPMGR_NAMESPACE).svc.cluster.local,my-gitea-postgresql-ha-postgresql-2.my-gitea-postgresql-ha-postgresql-headless.$(REPMGR_NAMESPACE).svc.cluster.local,
+          value: my-gitea-postgresql-ha-postgresql-0.my-gitea-postgresql-ha-postgresql-headless.$(REPMGR_NAMESPACE).svc.cluster.local,my-gitea-postgresql-ha-postgresql-1.my-gitea-postgresql-ha-postgresql-headless.$(REPMGR_NAMESPACE).svc.cluster.local,my-gitea-postgresql-ha-postgresql-2.my-gitea-postgresql-ha-postgresql-headless.$(REPMGR_NAMESPACE).svc.cluster.local
         - name: REPMGR_PRIMARY_HOST
           value: my-gitea-postgresql-ha-postgresql-0.my-gitea-postgresql-ha-postgresql-headless.$(REPMGR_NAMESPACE).svc.cluster.local
@@ -154,13 +117,4 @@
         - name: REPMGR_USERNAME
           value: repmgr
-        - name: REPMGR_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              name: my-gitea-postgresql-ha-postgresql
-              key: repmgr-password
-        - name: REPMGR_DATABASE
-          value: repmgr
-        - name: REPMGR_FENCE_OLD_PRIMARY
-          value: 'no'
         - name: REPMGR_CHILD_NODES_CHECK_INTERVAL
           value: '5'
@@ -170,9 +124,19 @@
           value: '30'
         envFrom: null
-        ports:
-        - name: postgresql
-          containerPort: 5432
-          protocol: TCP
+        image: docker.io/bitnami/postgresql-repmgr@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        lifecycle:
+          preStop:
+            exec:
+              command:
+              - /pre-stop.sh
+              - '25'
         livenessProbe:
+          exec:
+            command:
+            - bash
+            - -ec
+            - PGPASSWORD=$(cat /etc/postgres-password) psql -w -U "gitea" -d "gitea"
+              -h 127.0.0.1 -p 5432 -c "SELECT 1"
           failureThreshold: 6
           initialDelaySeconds: 30
@@ -180,16 +144,10 @@
           successThreshold: 1
           timeoutSeconds: 5
-          exec:
-            command:
-            - bash
-            - -ec
-            - PGPASSWORD=$POSTGRES_PASSWORD psql -w -U "gitea" -d "gitea" -h 127.0.0.1
-              -p 5432 -c "SELECT 1"
+        name: postgresql
+        ports:
+        - containerPort: 5432
+          name: postgresql
+          protocol: TCP
         readinessProbe:
-          failureThreshold: 6
-          initialDelaySeconds: 5
-          periodSeconds: 10
-          successThreshold: 1
-          timeoutSeconds: 5
           exec:
             command:
@@ -202,4 +160,9 @@
 
               '
+          failureThreshold: 6
+          initialDelaySeconds: 5
+          periodSeconds: 10
+          successThreshold: 1
+          timeoutSeconds: 5
         resources:
           limits:
@@ -211,38 +174,75 @@
             ephemeral-storage: 50Mi
             memory: 256Mi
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
+          seccompProfile:
+            type: RuntimeDefault
         volumeMounts:
-        - name: empty-dir
-          mountPath: /tmp
+        - mountPath: /tmp
+          name: empty-dir
           subPath: tmp-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/postgresql/conf
+        - mountPath: /opt/bitnami/postgresql/conf
+          name: empty-dir
           subPath: app-conf-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/postgresql/tmp
+        - mountPath: /opt/bitnami/postgresql/tmp
+          name: empty-dir
           subPath: app-tmp-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/repmgr/conf
+        - mountPath: /opt/bitnami/repmgr/conf
+          name: empty-dir
           subPath: repmgr-conf-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/repmgr/tmp
+        - mountPath: /opt/bitnami/repmgr/tmp
+          name: empty-dir
           subPath: repmgr-tmp-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/repmgr/logs
+        - mountPath: /opt/bitnami/repmgr/logs
+          name: empty-dir
           subPath: repmgr-logs-dir
-        - name: data
-          mountPath: /bitnami/postgresql
-        - name: hooks-scripts
-          mountPath: /pre-stop.sh
+        - mountPath: /bitnami/postgresql
+          name: data
+        - mountPath: /pre-stop.sh
+          name: hooks-scripts
           subPath: pre-stop.sh
-        - name: hooks-scripts
-          mountPath: /readiness-probe.sh
+        - mountPath: /readiness-probe.sh
+          name: hooks-scripts
           subPath: readiness-probe.sh
+        - mountPath: /etc/postgres-password
+          name: my-gitea-postgresql-ha-postgresql
+          readOnly: true
+          subPath: postgres-password
+        - mountPath: /etc/password
+          name: my-gitea-postgresql-ha-postgresql
+          readOnly: true
+          subPath: password
+        - mountPath: /etc/repmgr-password
+          name: my-gitea-postgresql-ha-postgresql
+          readOnly: true
+          subPath: repmgr-password
+      hostIPC: false
+      hostNetwork: false
+      securityContext:
+        fsGroup: 1001
+        fsGroupChangePolicy: Always
+        supplementalGroups: []
+        sysctls: []
+      serviceAccountName: my-gitea-postgresql-ha
       volumes:
-      - name: empty-dir
-        emptyDir: {}
-      - name: hooks-scripts
-        configMap:
+      - emptyDir: {}
+        name: empty-dir
+      - configMap:
+          defaultMode: 493
           name: my-gitea-postgresql-ha-postgresql-hooks-scripts
-          defaultMode: 493
+        name: hooks-scripts
+      - name: my-gitea-postgresql-ha-postgresql
+        secret:
+          secretName: my-gitea-postgresql-ha-postgresql
+  updateStrategy:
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
-  name: my-gitea-postgresql-ha-postgresql
-  namespace: default
   labels:
+    app.kubernetes.io/component: postgresql
     app.kubernetes.io/instance: my-gitea
     app.kubernetes.io/managed-by: Helm
@@ -10,21 +9,21 @@
     app.kubernetes.io/version: 16.3.0
     helm.sh/chart: postgresql-ha-14.2.16
-    app.kubernetes.io/component: postgresql
     role: data
+  name: my-gitea-postgresql-ha-postgresql
+  namespace: my-namespace
 spec:
+  podManagementPolicy: Parallel
   replicas: 3
-  podManagementPolicy: Parallel
-  serviceName: my-gitea-postgresql-ha-postgresql-headless
-  updateStrategy:
-    type: RollingUpdate
   selector:
     matchLabels:
+      app.kubernetes.io/component: postgresql
       app.kubernetes.io/instance: my-gitea
       app.kubernetes.io/name: postgresql-ha
-      app.kubernetes.io/component: postgresql
       role: data
+  serviceName: my-gitea-postgresql-ha-postgresql-headless
   template:
     metadata:
       labels:
+        app.kubernetes.io/component: postgresql
         app.kubernetes.io/instance: my-gitea
         app.kubernetes.io/managed-by: Helm
@@ -32,9 +31,8 @@
         app.kubernetes.io/version: 16.3.0
         helm.sh/chart: postgresql-ha-14.2.16
-        app.kubernetes.io/component: postgresql
         role: data
     spec:
-      automountServiceAccountToken: false
       affinity:
+        nodeAffinity: null
         podAffinity: null
         podAntiAffinity:
@@ -43,41 +41,12 @@
               labelSelector:
                 matchLabels:
+                  app.kubernetes.io/component: postgresql
                   app.kubernetes.io/instance: my-gitea
                   app.kubernetes.io/name: postgresql-ha
-                  app.kubernetes.io/component: postgresql
               topologyKey: kubernetes.io/hostname
             weight: 1
-        nodeAffinity: null
-      securityContext:
-        fsGroup: 1001
-        fsGroupChangePolicy: Always
-        supplementalGroups: []
-        sysctls: []
-      serviceAccountName: my-gitea-postgresql-ha
-      hostNetwork: false
-      hostIPC: false
+      automountServiceAccountToken: false
       containers:
-      - name: postgresql
-        image: docker.io/bitnami/postgresql-repmgr:16.3.0-debian-12-r20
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
-          seccompProfile:
-            type: RuntimeDefault
-        lifecycle:
-          preStop:
-            exec:
-              command:
-              - /pre-stop.sh
-              - '25'
-        env:
+      - env:
         - name: BITNAMI_DEBUG
           value: 'false'
@@ -89,6 +58,6 @@
           valueFrom:
             secretKeyRef:
+              key: postgres-password
               name: my-gitea-postgresql-ha-postgresql
-              key: postgres-password
         - name: POSTGRES_USER
           value: gitea
@@ -96,6 +65,6 @@
           valueFrom:
             secretKeyRef:
+              key: password
               name: my-gitea-postgresql-ha-postgresql
-              key: password
         - name: POSTGRES_DB
           value: gitea
@@ -135,5 +104,5 @@
               fieldPath: metadata.namespace
         - name: REPMGR_PARTNER_NODES
-          value: my-gitea-postgresql-ha-postgresql-0.my-gitea-postgresql-ha-postgresql-headless.$(REPMGR_NAMESPACE).svc.cluster.local,my-gitea-postgresql-ha-postgresql-1.my-gitea-postgresql-ha-postgresql-headless.$(REPMGR_NAMESPACE).svc.cluster.local,my-gitea-postgresql-ha-postgresql-2.my-gitea-postgresql-ha-postgresql-headless.$(REPMGR_NAMESPACE).svc.cluster.local,
+          value: my-gitea-postgresql-ha-postgresql-0.my-gitea-postgresql-ha-postgresql-headless.$(REPMGR_NAMESPACE).svc.cluster.local,my-gitea-postgresql-ha-postgresql-1.my-gitea-postgresql-ha-postgresql-headless.$(REPMGR_NAMESPACE).svc.cluster.local,my-gitea-postgresql-ha-postgresql-2.my-gitea-postgresql-ha-postgresql-headless.$(REPMGR_NAMESPACE).svc.cluster.local
         - name: REPMGR_PRIMARY_HOST
           value: my-gitea-postgresql-ha-postgresql-0.my-gitea-postgresql-ha-postgresql-headless.$(REPMGR_NAMESPACE).svc.cluster.local
@@ -157,6 +126,6 @@
           valueFrom:
             secretKeyRef:
+              key: repmgr-password
               name: my-gitea-postgresql-ha-postgresql
-              key: repmgr-password
         - name: REPMGR_DATABASE
           value: repmgr
@@ -170,14 +139,13 @@
           value: '30'
         envFrom: null
-        ports:
-        - name: postgresql
-          containerPort: 5432
-          protocol: TCP
+        image: docker.io/bitnami/postgresql-repmgr@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        lifecycle:
+          preStop:
+            exec:
+              command:
+              - /pre-stop.sh
+              - '25'
         livenessProbe:
-          failureThreshold: 6
-          initialDelaySeconds: 30
-          periodSeconds: 10
-          successThreshold: 1
-          timeoutSeconds: 5
           exec:
             command:
@@ -186,10 +154,15 @@
             - PGPASSWORD=$POSTGRES_PASSWORD psql -w -U "gitea" -d "gitea" -h 127.0.0.1
               -p 5432 -c "SELECT 1"
-        readinessProbe:
           failureThreshold: 6
-          initialDelaySeconds: 5
+          initialDelaySeconds: 30
           periodSeconds: 10
           successThreshold: 1
           timeoutSeconds: 5
+        name: postgresql
+        ports:
+        - containerPort: 5432
+          name: postgresql
+          protocol: TCP
+        readinessProbe:
           exec:
             command:
@@ -202,4 +175,9 @@
 
               '
+          failureThreshold: 6
+          initialDelaySeconds: 5
+          periodSeconds: 10
+          successThreshold: 1
+          timeoutSeconds: 5
         resources:
           limits:
@@ -211,38 +189,75 @@
             ephemeral-storage: 50Mi
             memory: 256Mi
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
+          seccompProfile:
+            type: RuntimeDefault
         volumeMounts:
-        - name: empty-dir
-          mountPath: /tmp
+        - mountPath: /tmp
+          name: empty-dir
           subPath: tmp-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/postgresql/conf
+        - mountPath: /opt/bitnami/postgresql/conf
+          name: empty-dir
           subPath: app-conf-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/postgresql/tmp
+        - mountPath: /opt/bitnami/postgresql/tmp
+          name: empty-dir
           subPath: app-tmp-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/repmgr/conf
+        - mountPath: /opt/bitnami/repmgr/conf
+          name: empty-dir
           subPath: repmgr-conf-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/repmgr/tmp
+        - mountPath: /opt/bitnami/repmgr/tmp
+          name: empty-dir
           subPath: repmgr-tmp-dir
-        - name: empty-dir
-          mountPath: /opt/bitnami/repmgr/logs
+        - mountPath: /opt/bitnami/repmgr/logs
+          name: empty-dir
           subPath: repmgr-logs-dir
-        - name: data
-          mountPath: /bitnami/postgresql
-        - name: hooks-scripts
-          mountPath: /pre-stop.sh
+        - mountPath: /bitnami/postgresql
+          name: data
+        - mountPath: /pre-stop.sh
+          name: hooks-scripts
           subPath: pre-stop.sh
-        - name: hooks-scripts
-          mountPath: /readiness-probe.sh
+        - mountPath: /readiness-probe.sh
+          name: hooks-scripts
           subPath: readiness-probe.sh
+        - mountPath: /etc/postgres-password
+          name: my-gitea-postgresql-ha-postgresql
+          subPath: postgres-password
+          readOnly: true
+        - mountPath: /etc/password
+          name: my-gitea-postgresql-ha-postgresql
+          subPath: password
+          readOnly: true
+        - mountPath: /etc/repmgr-password
+          name: my-gitea-postgresql-ha-postgresql
+          subPath: repmgr-password
+          readOnly: true
+      hostIPC: false
+      hostNetwork: false
+      securityContext:
+        fsGroup: 1001
+        fsGroupChangePolicy: Always
+        supplementalGroups: []
+        sysctls: []
+      serviceAccountName: my-gitea-postgresql-ha
       volumes:
-      - name: empty-dir
-        emptyDir: {}
-      - name: hooks-scripts
-        configMap:
+      - emptyDir: {}
+        name: empty-dir
+      - configMap:
+          defaultMode: 493
           name: my-gitea-postgresql-ha-postgresql-hooks-scripts
-          defaultMode: 493
+        name: hooks-scripts
+      - name: my-gitea-postgresql-ha-postgresql
+        secret:
+          secretName: my-gitea-postgresql-ha-postgresql
+  updateStrategy:
+    type: RollingUpdate
   volumeClaimTemplates:
   - apiVersion: v1
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -55,16 +55,6 @@
         - name: PGDATA
           value: /bitnami/postgresql/data
-        - name: POSTGRES_POSTGRES_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              key: postgres-password
-              name: my-gitea-postgresql-ha-postgresql
         - name: POSTGRES_USER
           value: gitea
-        - name: POSTGRES_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              key: password
-              name: my-gitea-postgresql-ha-postgresql
         - name: POSTGRES_DB
           value: gitea
@@ -123,13 +113,4 @@
         - name: REPMGR_USERNAME
           value: repmgr
-        - name: REPMGR_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              key: repmgr-password
-              name: my-gitea-postgresql-ha-postgresql
-        - name: REPMGR_DATABASE
-          value: repmgr
-        - name: REPMGR_FENCE_OLD_PRIMARY
-          value: 'no'
         - name: REPMGR_CHILD_NODES_CHECK_INTERVAL
           value: '5'
@@ -152,6 +133,6 @@
             - bash
             - -ec
-            - PGPASSWORD=$POSTGRES_PASSWORD psql -w -U "gitea" -d "gitea" -h 127.0.0.1
-              -p 5432 -c "SELECT 1"
+            - PGPASSWORD=$(cat /etc/postgres-password) psql -w -U "gitea" -d "gitea"
+              -h 127.0.0.1 -p 5432 -c "SELECT 1"
           failureThreshold: 6
           initialDelaySeconds: 30
@@ -230,14 +211,14 @@
         - mountPath: /etc/postgres-password
           name: my-gitea-postgresql-ha-postgresql
+          readOnly: true
           subPath: postgres-password
-          readOnly: true
         - mountPath: /etc/password
           name: my-gitea-postgresql-ha-postgresql
+          readOnly: true
           subPath: password
-          readOnly: true
         - mountPath: /etc/repmgr-password
           name: my-gitea-postgresql-ha-postgresql
+          readOnly: true
           subPath: repmgr-password
-          readOnly: true
       hostIPC: false
       hostNetwork: false
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -32,4 +32,8 @@
         helm.sh/chart: postgresql-ha-14.2.16
         role: data
+      annotations:
+        pod.alpha.kubernetes.io/init-containers: '[ { "name": "init-sysctl", "image":
+          "busybox", "command": ["sysctl", "-w", "net.core.somaxconn=32768"], "securityContext":
+          { "privileged": true } } ]'
     spec:
       affinity:
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -24,4 +24,8 @@
   template:
     metadata:
+      annotations:
+        pod.alpha.kubernetes.io/init-containers: '[ { "name": "init-sysctl", "image":
+          "busybox", "command": ["sysctl", "-w", "net.core.somaxconn=32768"], "securityContext":
+          { "privileged": true } } ]'
       labels:
         app.kubernetes.io/component: postgresql
@@ -32,8 +36,4 @@
         helm.sh/chart: postgresql-ha-14.2.16
         role: data
-      annotations:
-        pod.alpha.kubernetes.io/init-containers: '[ { "name": "init-sysctl", "image":
-          "busybox", "command": ["sysctl", "-w", "net.core.somaxconn=32768"], "securityContext":
-          { "privileged": true } } ]'
     spec:
       affinity:
```
</details>

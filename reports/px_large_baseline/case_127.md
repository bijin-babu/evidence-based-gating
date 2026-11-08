# case_127 · StatefulSet `my-gitea-postgresql-ha-postgresql`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 environment variables changed/removed: $.spec.template.spec.containers[0].env[3].name, $.spec.template.spec.containers[0].env[3].value (+7 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts.length<br>P1 volumes changed/removed: $.spec.template.spec.volumes.length |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[3].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[3].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[3].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[5].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[5].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[5].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[32].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[32].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[32].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe.exec.command[2]` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.volumes.length` | ⚠️ **not a security setting – blocks gate v2** |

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
@@ -86,16 +55,10 @@
         - name: PGDATA
           value: /bitnami/postgresql/data
-        - name: POSTGRES_POSTGRES_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              name: my-gitea-postgresql-ha-postgresql
-              key: postgres-password
+        - name: POSTGRES_POSTGRES_PASSWORD_FILE
+          value: /etc/secrets/postgres-password
         - name: POSTGRES_USER
           value: gitea
-        - name: POSTGRES_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              name: my-gitea-postgresql-ha-postgresql
-              key: password
+        - name: POSTGRES_PASSWORD_FILE
+          value: /etc/secrets/password
         - name: POSTGRES_DB
           value: gitea
@@ -154,9 +117,6 @@
         - name: REPMGR_USERNAME
           value: repmgr
-        - name: REPMGR_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              name: my-gitea-postgresql-ha-postgresql
-              key: repmgr-password
+        - name: REPMGR_PASSWORD_FILE
+          value: /etc/secrets/repmgr-password
         - name: REPMGR_DATABASE
           value: repmgr
@@ -170,9 +130,19 @@
           value: '30'
         envFrom: null
-        ports:
-        - name: postgresql
-          containerPort: 5432
-          protocol: TCP
+        image: docker.io/bitnami/postgresql-repmgr@sha256:<digest>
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
+            - PGPASSWORD=$(cat /etc/secrets/postgres-password) psql -w -U "gitea"
+              -d "gitea" -h 127.0.0.1 -p 5432 -c "SELECT 1"
           failureThreshold: 6
           initialDelaySeconds: 30
@@ -180,16 +150,10 @@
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
@@ -202,4 +166,9 @@
 
               '
+          failureThreshold: 6
+          initialDelaySeconds: 5
+          periodSeconds: 10
+          successThreshold: 1
+          timeoutSeconds: 5
         resources:
           limits:
@@ -211,38 +180,81 @@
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
+          runAsUser: 10000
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
+        - mountPath: /etc/secrets/postgres-password
+          name: postgres-password
+          subPath: postgres-password
+        - mountPath: /etc/secrets/password
+          name: password
+          subPath: password
+        - mountPath: /etc/secrets/repmgr-password
+          name: repmgr-password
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
+      - secret:
+          defaultMode: 420
+          secretName: my-gitea-postgresql-ha-postgresql
+        name: postgres-password
+      - secret:
+          defaultMode: 420
+          secretName: my-gitea-postgresql-ha-postgresql
+        name: password
+      - secret:
+          defaultMode: 420
+          secretName: my-gitea-postgresql-ha-postgresql
+        name: repmgr-password
+  updateStrategy:
+    type: RollingUpdate
   volumeClaimTemplates:
   - apiVersion: v1
```

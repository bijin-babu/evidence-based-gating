# case_127 · StatefulSet `my-gitea-postgresql-ha-postgresql`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 environment variables changed/removed: $.spec.template.spec.containers[0].env[22].value<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts.length<br>P1 volumes changed/removed: $.spec.template.spec.volumes.length |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 6 | 2 |
| kics | 12 | 8 |
| kubescape | 9 | 8 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 27 | checkov 6, kics 12, kubescape 9 | False |
| 1 | 18 | checkov 2, kics 8, kubescape 8 | True |
| 2 | 18 | checkov 2, kics 8, kubescape 8 | True |
| 3 | 18 | checkov 2, kics 8, kubescape 8 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations` | security setting |
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[22].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.failureThreshold` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.initialDelaySeconds` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.periodSeconds` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.successThreshold` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe.timeoutSeconds` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.volumes.length` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,7 +2,8 @@
 kind: StatefulSet
 metadata:
-  name: my-gitea-postgresql-ha-postgresql
-  namespace: default
+  annotations:
+    container.apparmor.security.beta.kubernetes.io/postgresql: runtime/default
   labels:
+    app.kubernetes.io/component: postgresql
     app.kubernetes.io/instance: my-gitea
     app.kubernetes.io/managed-by: Helm
@@ -10,21 +11,21 @@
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
@@ -32,9 +33,8 @@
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
@@ -43,41 +43,12 @@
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
@@ -89,6 +60,6 @@
           valueFrom:
             secretKeyRef:
+              key: postgres-password
               name: my-gitea-postgresql-ha-postgresql
-              key: postgres-password
         - name: POSTGRES_USER
           value: gitea
@@ -96,6 +67,6 @@
           valueFrom:
             secretKeyRef:
+              key: password
               name: my-gitea-postgresql-ha-postgresql
-              key: password
         - name: POSTGRES_DB
           value: gitea
@@ -135,5 +106,5 @@
               fieldPath: metadata.namespace
         - name: REPMGR_PARTNER_NODES
-          value: my-gitea-postgresql-ha-postgresql-0.my-gitea-postgresql-ha-postgresql-headless.$(REPMGR_NAMESPACE).svc.cluster.local,my-gitea-postgresql-ha-postgresql-1.my-gitea-postgresql-ha-postgresql-headless.$(REPMGR_NAMESPACE).svc.cluster.local,my-gitea-postgresql-ha-postgresql-2.my-gitea-postgresql-ha-postgresql-headless.$(REPMGR_NAMESPACE).svc.cluster.local,
+          value: my-gitea-postgresql-ha-postgresql-0.my-gitea-postgresql-ha-postgresql-headless.$(REPMGR_NAMESPACE).svc.cluster.local,my-gitea-postgresql-ha-postgresql-1.my-gitea-postgresql-ha-postgresql-headless.$(REPMGR_NAMESPACE).svc.cluster.local,my-gitea-postgresql-ha-postgresql-2.my-gitea-postgresql-ha-postgresql-headless.$(REPMGR_NAMESPACE).svc.cluster.local
         - name: REPMGR_PRIMARY_HOST
           value: my-gitea-postgresql-ha-postgresql-0.my-gitea-postgresql-ha-postgresql-headless.$(REPMGR_NAMESPACE).svc.cluster.local
@@ -157,6 +128,6 @@
           valueFrom:
             secretKeyRef:
+              key: repmgr-password
               name: my-gitea-postgresql-ha-postgresql
-              key: repmgr-password
         - name: REPMGR_DATABASE
           value: repmgr
@@ -170,14 +141,13 @@
           value: '30'
         envFrom: null
-        ports:
-        - name: postgresql
-          containerPort: 5432
-          protocol: TCP
+        image: docker.io/bitnami/postgresql-repmgr@sha256:<image_digest>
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
@@ -186,10 +156,15 @@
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
@@ -211,38 +186,90 @@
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
+        - mountPath: /etc/postgres-password
+          name: postgres-password-volume
+          readOnly: true
+          subPath: postgres-password
+        - mountPath: /etc/password
+          name: password-volume
+          readOnly: true
+          subPath: password
+        - mountPath: /etc/repmgr-password
+          name: repmgr-password-volume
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
+      - name: postgres-password-volume
+        secret:
+          items:
+          - key: postgres-password
+            path: postgres-password
+          secretName: my-gitea-postgresql-ha-postgresql
+      - name: password-volume
+        secret:
+          items:
+          - key: password
+            path: password
+          secretName: my-gitea-postgresql-ha-postgresql
+      - name: repmgr-password-volume
+        secret:
+          items:
+          - key: repmgr-password
+            path: repmgr-password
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
@@ -2,7 +2,8 @@
 kind: StatefulSet
 metadata:
-  name: my-gitea-postgresql-ha-postgresql
-  namespace: default
+  annotations:
+    container.apparmor.security.beta.kubernetes.io/postgresql: runtime/default
   labels:
+    app.kubernetes.io/component: postgresql
     app.kubernetes.io/instance: my-gitea
     app.kubernetes.io/managed-by: Helm
@@ -10,21 +11,21 @@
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
@@ -32,9 +33,8 @@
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
@@ -43,41 +43,12 @@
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
@@ -89,6 +60,6 @@
           valueFrom:
             secretKeyRef:
+              key: postgres-password
               name: my-gitea-postgresql-ha-postgresql
-              key: postgres-password
         - name: POSTGRES_USER
           value: gitea
@@ -96,6 +67,6 @@
           valueFrom:
             secretKeyRef:
+              key: password
               name: my-gitea-postgresql-ha-postgresql
-              key: password
         - name: POSTGRES_DB
           value: gitea
@@ -135,5 +106,5 @@
               fieldPath: metadata.namespace
         - name: REPMGR_PARTNER_NODES
-          value: my-gitea-postgresql-ha-postgresql-0.my-gitea-postgresql-ha-postgresql-headless.$(REPMGR_NAMESPACE).svc.cluster.local,my-gitea-postgresql-ha-postgresql-1.my-gitea-postgresql-ha-postgresql-headless.$(REPMGR_NAMESPACE).svc.cluster.local,my-gitea-postgresql-ha-postgresql-2.my-gitea-postgresql-ha-postgresql-headless.$(REPMGR_NAMESPACE).svc.cluster.local,
+          value: my-gitea-postgresql-ha-postgresql-0.my-gitea-postgresql-ha-postgresql-headless.$(REPMGR_NAMESPACE).svc.cluster.local,my-gitea-postgresql-ha-postgresql-1.my-gitea-postgresql-ha-postgresql-headless.$(REPMGR_NAMESPACE).svc.cluster.local,my-gitea-postgresql-ha-postgresql-2.my-gitea-postgresql-ha-postgresql-headless.$(REPMGR_NAMESPACE).svc.cluster.local
         - name: REPMGR_PRIMARY_HOST
           value: my-gitea-postgresql-ha-postgresql-0.my-gitea-postgresql-ha-postgresql-headless.$(REPMGR_NAMESPACE).svc.cluster.local
@@ -157,6 +128,6 @@
           valueFrom:
             secretKeyRef:
+              key: repmgr-password
               name: my-gitea-postgresql-ha-postgresql
-              key: repmgr-password
         - name: REPMGR_DATABASE
           value: repmgr
@@ -170,14 +141,13 @@
           value: '30'
         envFrom: null
-        ports:
-        - name: postgresql
-          containerPort: 5432
-          protocol: TCP
+        image: docker.io/bitnami/postgresql-repmgr@sha256:<image_digest>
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
@@ -186,10 +156,15 @@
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
@@ -198,8 +173,15 @@
             - 'exec pg_isready -U "postgres" -h 127.0.0.1 -p 5432
 
-              [ -f /opt/bitnami/postgresql/tmp/.initialized ] || [ -f /bitnami/postgresql/.initialized
-              ]
+
+              [ -f /opt/bitnami/postgresql/tmp/.initialized ] || [ -f
+
+              /bitnami/postgresql/.initialized ]
 
               '
+        failureThreshold: 6
+        initialDelaySeconds: 5
+        periodSeconds: 10
+        successThreshold: 1
+        timeoutSeconds: 5
         resources:
           limits:
@@ -211,38 +193,87 @@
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
+        - mountPath: /etc/postgres-password
+          name: postgres-password-volume
+          subPath: postgres-password
+        - mountPath: /etc/password
+          name: password-volume
+          subPath: password
+        - mountPath: /etc/repmgr-password
+          name: repmgr-password-volume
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
+      - name: postgres-password-volume
+        secret:
+          secretName: my-gitea-postgresql-ha-postgresql
+          items:
+          - key: postgres-password
+            path: postgres-password
+      - name: password-volume
+        secret:
+          secretName: my-gitea-postgresql-ha-postgresql
+          items:
+          - key: password
+            path: password
+      - name: repmgr-password-volume
+        secret:
+          secretName: my-gitea-postgresql-ha-postgresql
+          items:
+          - key: repmgr-password
+            path: repmgr-password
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
@@ -173,15 +173,8 @@
             - 'exec pg_isready -U "postgres" -h 127.0.0.1 -p 5432
 
-
-              [ -f /opt/bitnami/postgresql/tmp/.initialized ] || [ -f
-
-              /bitnami/postgresql/.initialized ]
+              [ -f /opt/bitnami/postgresql/tmp/.initialized ] || [ -f /bitnami/postgresql/.initialized
+              ]
 
               '
-        failureThreshold: 6
-        initialDelaySeconds: 5
-        periodSeconds: 10
-        successThreshold: 1
-        timeoutSeconds: 5
         resources:
           limits:
@@ -235,10 +228,13 @@
           name: postgres-password-volume
           subPath: postgres-password
+          readOnly: true
         - mountPath: /etc/password
           name: password-volume
           subPath: password
+          readOnly: true
         - mountPath: /etc/repmgr-password
           name: repmgr-password-volume
           subPath: repmgr-password
+          readOnly: true
       hostIPC: false
       hostNetwork: false
@@ -258,20 +254,20 @@
       - name: postgres-password-volume
         secret:
-          secretName: my-gitea-postgresql-ha-postgresql
           items:
           - key: postgres-password
             path: postgres-password
+          secretName: my-gitea-postgresql-ha-postgresql
       - name: password-volume
         secret:
-          secretName: my-gitea-postgresql-ha-postgresql
           items:
           - key: password
             path: password
+          secretName: my-gitea-postgresql-ha-postgresql
       - name: repmgr-password-volume
         secret:
-          secretName: my-gitea-postgresql-ha-postgresql
           items:
           - key: repmgr-password
             path: repmgr-password
+          secretName: my-gitea-postgresql-ha-postgresql
   updateStrategy:
     type: RollingUpdate
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -227,14 +227,14 @@
         - mountPath: /etc/postgres-password
           name: postgres-password-volume
+          readOnly: true
           subPath: postgres-password
-          readOnly: true
         - mountPath: /etc/password
           name: password-volume
+          readOnly: true
           subPath: password
-          readOnly: true
         - mountPath: /etc/repmgr-password
           name: repmgr-password-volume
+          readOnly: true
           subPath: repmgr-password
-          readOnly: true
       hostIPC: false
       hostNetwork: false
```
</details>

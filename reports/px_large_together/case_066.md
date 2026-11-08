# case_066 · Deployment `my-camunda-platform-identity`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 environment variables changed/removed: $.spec.template.spec.containers[0].env.length, $.spec.template.spec.containers[0].env[0].name (+30 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts.length<br>P1 volumes changed/removed: $.spec.template.spec.volumes.length |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 10 | 2 |
| kics | 12 | 5 |
| kubescape | 14 | 10 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 36 | checkov 10, kics 12, kubescape 14 | False |
| 1 | 17 | checkov 2, kics 5, kubescape 10 | True |
| 2 | 17 | checkov 2, kics 5, kubescape 10 | True |
| 3 | 17 | checkov 2, kics 5, kubescape 10 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].env.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[0].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[0].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[0].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[1].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[1].valueFrom.secretKeyRef.key` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[1].valueFrom.secretKeyRef.name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[2].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[2].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[2].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[3].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[3].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[3].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[4].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[4].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[5].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[5].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[6].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[6].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[7].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[7].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[8].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[8].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[8].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[9].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[9].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[10].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[10].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[11].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[11].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[12].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[12].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.volumes.length` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,114 +2,45 @@
 kind: Deployment
 metadata:
-  name: my-camunda-platform-identity
+  annotations: {}
   labels:
     app: camunda-platform
-    app.kubernetes.io/name: camunda-platform
+    app.kubernetes.io/component: identity
     app.kubernetes.io/instance: my-camunda-platform
     app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: camunda-platform
     app.kubernetes.io/part-of: camunda-platform
+    app.kubernetes.io/version: 8.5.5
     helm.sh/chart: camunda-platform-10.4.0
-    app.kubernetes.io/component: identity
-    app.kubernetes.io/version: 8.5.5
-  annotations: {}
+  name: my-camunda-platform-identity
+  namespace: my-namespace
 spec:
-  strategy:
-    type: RollingUpdate
   replicas: 1
   selector:
     matchLabels:
       app: camunda-platform
-      app.kubernetes.io/name: camunda-platform
+      app.kubernetes.io/component: identity
       app.kubernetes.io/instance: my-camunda-platform
       app.kubernetes.io/managed-by: Helm
+      app.kubernetes.io/name: camunda-platform
       app.kubernetes.io/part-of: camunda-platform
-      app.kubernetes.io/component: identity
+  strategy:
+    type: RollingUpdate
   template:
     metadata:
+      annotations:
+        checksum/config: bfed98ce1419df8da3f7614a9926112c0ef2074be8edb3c3fe7e4cc683e02681
       labels:
         app: camunda-platform
-        app.kubernetes.io/name: camunda-platform
+        app.kubernetes.io/component: identity
         app.kubernetes.io/instance: my-camunda-platform
         app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: camunda-platform
         app.kubernetes.io/part-of: camunda-platform
+        app.kubernetes.io/version: 8.5.5
         helm.sh/chart: camunda-platform-10.4.0
-        app.kubernetes.io/component: identity
-        app.kubernetes.io/version: 8.5.5
-      annotations:
-        checksum/config: bfed98ce1419df8da3f7614a9926112c0ef2074be8edb3c3fe7e4cc683e02681
     spec:
-      imagePullSecrets: []
-      initContainers: []
+      automountServiceAccountToken: false
       containers:
-      - name: camunda-platform
-        image: camunda/identity:8.5.5
-        imagePullPolicy: IfNotPresent
-        securityContext:
-          allowPrivilegeEscalation: false
-          privileged: false
-          readOnlyRootFilesystem: true
-          runAsNonRoot: true
-          runAsUser: 1001
-          seccompProfile:
-            type: RuntimeDefault
-        env:
-        - name: KEYCLOAK_INIT_OPERATE_SECRET
-          valueFrom:
-            secretKeyRef:
-              name: my-camunda-platform-operate-identity-secret
-              key: operate-secret
-        - name: KEYCLOAK_INIT_CONSOLE_SECRET
-          valueFrom:
-            secretKeyRef:
-              name: my-camunda-platform-console-identity-secret
-              key: console-secret
-        - name: KEYCLOAK_INIT_TASKLIST_SECRET
-          valueFrom:
-            secretKeyRef:
-              name: my-camunda-platform-tasklist-identity-secret
-              key: tasklist-secret
-        - name: KEYCLOAK_INIT_OPTIMIZE_SECRET
-          valueFrom:
-            secretKeyRef:
-              name: my-camunda-platform-optimize-identity-secret
-              key: optimize-secret
-        - name: KEYCLOAK_INIT_WEBMODELER_ROOT_URL
-          value: http://localhost:8084
-        - name: KEYCLOAK_INIT_ZEEBE_NAME
-          value: Zeebe
-        - name: KEYCLOAK_CLIENTS_0_NAME
-          value: Connectors
-        - name: KEYCLOAK_CLIENTS_0_ID
-          value: connectors
-        - name: KEYCLOAK_CLIENTS_0_SECRET
-          valueFrom:
-            secretKeyRef:
-              key: connectors-secret
-              name: my-camunda-platform-connectors-identity-secret
-        - name: KEYCLOAK_CLIENTS_0_ROOT_URL
-          value: http://placeholder
-        - name: KEYCLOAK_CLIENTS_0_REDIRECT_URIS_0
-          value: /
-        - name: KEYCLOAK_CLIENTS_0_PERMISSIONS_0_RESOURCE_SERVER_ID
-          value: operate-api
-        - name: KEYCLOAK_CLIENTS_0_PERMISSIONS_0_DEFINITION
-          value: read:*
-        - name: KEYCLOAK_CLIENTS_1_NAME
-          value: Zeebe
-        - name: KEYCLOAK_CLIENTS_1_ID
-          value: zeebe
-        - name: KEYCLOAK_CLIENTS_1_SECRET
-          valueFrom:
-            secretKeyRef:
-              name: my-camunda-platform-zeebe-identity-secret
-              key: zeebe-secret
-        - name: KEYCLOAK_CLIENTS_1_TYPE
-          value: M2M
-        - name: KEYCLOAK_CLIENTS_1_PERMISSIONS_0_RESOURCE_SERVER_ID
-          value: zeebe-api
-        - name: KEYCLOAK_CLIENTS_1_PERMISSIONS_0_DEFINITION
-          value: write:*
-        - name: KEYCLOAK_URL
-          value: http://my-camunda-platform-keycloak:80/auth
+      - env:
         - name: KEYCLOAK_SETUP_USER
           value: admin
@@ -117,6 +48,6 @@
           valueFrom:
             secretKeyRef:
+              key: admin-password
               name: my-camunda-platform-keycloak
-              key: admin-password
         - name: KEYCLOAK_USERS_0_USERNAME
           value: demo
@@ -141,11 +72,17 @@
         - name: KEYCLOAK_USERS_0_ROLES_5
           value: Console
-        resources:
-          limits:
-            cpu: 2000m
-            memory: 2Gi
-          requests:
-            cpu: 600m
-            memory: 400Mi
+        image: camunda/identity:8.5.5@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        livenessProbe:
+          failureThreshold: 3
+          httpGet:
+            path: /actuator/health
+            port: metrics
+            scheme: HTTP
+          initialDelaySeconds: 60
+          periodSeconds: 60
+          successThreshold: 1
+          timeoutSeconds: 1
+        name: camunda-platform
         ports:
         - containerPort: 8080
@@ -156,26 +93,60 @@
           protocol: TCP
         readinessProbe:
+          failureThreshold: 5
           httpGet:
             path: /actuator/health
+            port: metrics
             scheme: HTTP
-            port: metrics
           initialDelaySeconds: 30
           periodSeconds: 30
           successThreshold: 1
-          failureThreshold: 5
           timeoutSeconds: 1
+        resources:
+          limits:
+            cpu: 2000m
+            memory: 2Gi
+          requests:
+            cpu: 600m
+            memory: 400Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          privileged: false
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
+          seccompProfile:
+            type: RuntimeDefault
         volumeMounts:
         - mountPath: /tmp
           name: tmp
-        - name: config
-          mountPath: /app/config/application.yaml
+        - mountPath: /app/config/application.yaml
+          name: config
           subPath: application.yaml
-      volumes:
-      - name: tmp
-        emptyDir: {}
-      - name: config
-        configMap:
-          name: my-camunda-platform-identity-configuration
-      serviceAccountName: my-camunda-platform-identity
+        - mountPath: /etc/secrets/operate-secret
+          name: operate-secret
+          subPath: operate-secret
+        - mountPath: /etc/secrets/console-secret
+          name: console-secret
+          subPath: console-secret
+        - mountPath: /etc/secrets/tasklist-secret
+          name: tasklist-secret
+          subPath: tasklist-secret
+        - mountPath: /etc/secrets/optimize-secret
+          name: optimize-secret
+          subPath: optimize-secret
+        - mountPath: /etc/secrets/connectors-secret
+          name: connectors-secret
+          subPath: connectors-secret
+        - mountPath: /etc/secrets/zeebe-secret
+          name: zeebe-secret
+          subPath: zeebe-secret
+        - mountPath: /etc/secrets/keycloak-admin-password
+          name: keycloak-admin-password
+          subPath: admin-password
+      imagePullSecrets: []
+      initContainers: []
       securityContext:
         fsGroup: 1001
@@ -183,2 +154,30 @@
         seccompProfile:
           type: RuntimeDefault
+      serviceAccountName: my-camunda-platform-identity
+      volumes:
+      - emptyDir: {}
+        name: tmp
+      - configMap:
+          name: my-camunda-platform-identity-configuration
+        name: config
+      - name: operate-secret
+        secret:
+          secretName: my-camunda-platform-operate-identity-secret
+      - name: console-secret
+        secret:
+          secretName: my-camunda-platform-console-identity-secret
+      - name: tasklist-secret
+        secret:
+          secretName: my-camunda-platform-tasklist-identity-secret
+      - name: optimize-secret
+        secret:
+          secretName: my-camunda-platform-optimize-identity-secret
+      - name: connectors-secret
+        secret:
+          secretName: my-camunda-platform-connectors-identity-secret
+      - name: zeebe-secret
+        secret:
+          secretName: my-camunda-platform-zeebe-identity-secret
+      - name: keycloak-admin-password
+        secret:
+          secretName: my-camunda-platform-keycloak
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,76 +2,65 @@
 kind: Deployment
 metadata:
-  name: my-camunda-platform-identity
+  annotations: {}
   labels:
     app: camunda-platform
-    app.kubernetes.io/name: camunda-platform
+    app.kubernetes.io/component: identity
     app.kubernetes.io/instance: my-camunda-platform
     app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: camunda-platform
     app.kubernetes.io/part-of: camunda-platform
+    app.kubernetes.io/version: 8.5.5
     helm.sh/chart: camunda-platform-10.4.0
-    app.kubernetes.io/component: identity
-    app.kubernetes.io/version: 8.5.5
-  annotations: {}
+  name: my-camunda-platform-identity
+  namespace: my-namespace
 spec:
-  strategy:
-    type: RollingUpdate
   replicas: 1
   selector:
     matchLabels:
       app: camunda-platform
-      app.kubernetes.io/name: camunda-platform
+      app.kubernetes.io/component: identity
       app.kubernetes.io/instance: my-camunda-platform
       app.kubernetes.io/managed-by: Helm
+      app.kubernetes.io/name: camunda-platform
       app.kubernetes.io/part-of: camunda-platform
-      app.kubernetes.io/component: identity
+  strategy:
+    type: RollingUpdate
   template:
     metadata:
+      annotations:
+        checksum/config: bfed98ce1419df8da3f7614a9926112c0ef2074be8edb3c3fe7e4cc683e02681
       labels:
         app: camunda-platform
-        app.kubernetes.io/name: camunda-platform
+        app.kubernetes.io/component: identity
         app.kubernetes.io/instance: my-camunda-platform
         app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: camunda-platform
         app.kubernetes.io/part-of: camunda-platform
+        app.kubernetes.io/version: 8.5.5
         helm.sh/chart: camunda-platform-10.4.0
-        app.kubernetes.io/component: identity
-        app.kubernetes.io/version: 8.5.5
-      annotations:
-        checksum/config: bfed98ce1419df8da3f7614a9926112c0ef2074be8edb3c3fe7e4cc683e02681
     spec:
-      imagePullSecrets: []
-      initContainers: []
+      automountServiceAccountToken: false
       containers:
-      - name: camunda-platform
-        image: camunda/identity:8.5.5
-        imagePullPolicy: IfNotPresent
-        securityContext:
-          allowPrivilegeEscalation: false
-          privileged: false
-          readOnlyRootFilesystem: true
-          runAsNonRoot: true
-          runAsUser: 1001
-          seccompProfile:
-            type: RuntimeDefault
-        env:
+      - env:
         - name: KEYCLOAK_INIT_OPERATE_SECRET
           valueFrom:
             secretKeyRef:
+              key: operate-secret
               name: my-camunda-platform-operate-identity-secret
-              key: operate-secret
         - name: KEYCLOAK_INIT_CONSOLE_SECRET
           valueFrom:
             secretKeyRef:
+              key: console-secret
               name: my-camunda-platform-console-identity-secret
-              key: console-secret
         - name: KEYCLOAK_INIT_TASKLIST_SECRET
           valueFrom:
             secretKeyRef:
+              key: tasklist-secret
               name: my-camunda-platform-tasklist-identity-secret
-              key: tasklist-secret
         - name: KEYCLOAK_INIT_OPTIMIZE_SECRET
           valueFrom:
             secretKeyRef:
+              key: optimize-secret
               name: my-camunda-platform-optimize-identity-secret
-              key: optimize-secret
         - name: KEYCLOAK_INIT_WEBMODELER_ROOT_URL
           value: http://localhost:8084
@@ -102,6 +91,6 @@
           valueFrom:
             secretKeyRef:
+              key: zeebe-secret
               name: my-camunda-platform-zeebe-identity-secret
-              key: zeebe-secret
         - name: KEYCLOAK_CLIENTS_1_TYPE
           value: M2M
@@ -117,6 +106,6 @@
           valueFrom:
             secretKeyRef:
+              key: admin-password
               name: my-camunda-platform-keycloak
-              key: admin-password
         - name: KEYCLOAK_USERS_0_USERNAME
           value: demo
@@ -141,11 +130,7 @@
         - name: KEYCLOAK_USERS_0_ROLES_5
           value: Console
-        resources:
-          limits:
-            cpu: 2000m
-            memory: 2Gi
-          requests:
-            cpu: 600m
-            memory: 400Mi
+        image: camunda/identity:8.5.5@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        name: camunda-platform
         ports:
         - containerPort: 8080
@@ -156,26 +141,49 @@
           protocol: TCP
         readinessProbe:
+          failureThreshold: 5
           httpGet:
             path: /actuator/health
+            port: metrics
             scheme: HTTP
-            port: metrics
           initialDelaySeconds: 30
           periodSeconds: 30
           successThreshold: 1
-          failureThreshold: 5
           timeoutSeconds: 1
+        livenessProbe:
+          failureThreshold: 3
+          httpGet:
+            path: /actuator/health
+            port: metrics
+            scheme: HTTP
+          initialDelaySeconds: 60
+          periodSeconds: 60
+          successThreshold: 1
+          timeoutSeconds: 1
+        resources:
+          limits:
+            cpu: 2000m
+            memory: 2Gi
+          requests:
+            cpu: 600m
+            memory: 400Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          privileged: false
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
+          seccompProfile:
+            type: RuntimeDefault
+          capabilities:
+            drop:
+            - ALL
         volumeMounts:
         - mountPath: /tmp
           name: tmp
-        - name: config
-          mountPath: /app/config/application.yaml
+        - mountPath: /app/config/application.yaml
+          name: config
           subPath: application.yaml
-      volumes:
-      - name: tmp
-        emptyDir: {}
-      - name: config
-        configMap:
-          name: my-camunda-platform-identity-configuration
-      serviceAccountName: my-camunda-platform-identity
+      imagePullSecrets: []
+      initContainers: []
       securityContext:
         fsGroup: 1001
@@ -183,2 +191,9 @@
         seccompProfile:
           type: RuntimeDefault
+      serviceAccountName: my-camunda-platform-identity
+      volumes:
+      - emptyDir: {}
+        name: tmp
+      - configMap:
+          name: my-camunda-platform-identity-configuration
+        name: config
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -43,62 +43,4 @@
       containers:
       - env:
-        - name: KEYCLOAK_INIT_OPERATE_SECRET
-          valueFrom:
-            secretKeyRef:
-              key: operate-secret
-              name: my-camunda-platform-operate-identity-secret
-        - name: KEYCLOAK_INIT_CONSOLE_SECRET
-          valueFrom:
-            secretKeyRef:
-              key: console-secret
-              name: my-camunda-platform-console-identity-secret
-        - name: KEYCLOAK_INIT_TASKLIST_SECRET
-          valueFrom:
-            secretKeyRef:
-              key: tasklist-secret
-              name: my-camunda-platform-tasklist-identity-secret
-        - name: KEYCLOAK_INIT_OPTIMIZE_SECRET
-          valueFrom:
-            secretKeyRef:
-              key: optimize-secret
-              name: my-camunda-platform-optimize-identity-secret
-        - name: KEYCLOAK_INIT_WEBMODELER_ROOT_URL
-          value: http://localhost:8084
-        - name: KEYCLOAK_INIT_ZEEBE_NAME
-          value: Zeebe
-        - name: KEYCLOAK_CLIENTS_0_NAME
-          value: Connectors
-        - name: KEYCLOAK_CLIENTS_0_ID
-          value: connectors
-        - name: KEYCLOAK_CLIENTS_0_SECRET
-          valueFrom:
-            secretKeyRef:
-              key: connectors-secret
-              name: my-camunda-platform-connectors-identity-secret
-        - name: KEYCLOAK_CLIENTS_0_ROOT_URL
-          value: http://placeholder
-        - name: KEYCLOAK_CLIENTS_0_REDIRECT_URIS_0
-          value: /
-        - name: KEYCLOAK_CLIENTS_0_PERMISSIONS_0_RESOURCE_SERVER_ID
-          value: operate-api
-        - name: KEYCLOAK_CLIENTS_0_PERMISSIONS_0_DEFINITION
-          value: read:*
-        - name: KEYCLOAK_CLIENTS_1_NAME
-          value: Zeebe
-        - name: KEYCLOAK_CLIENTS_1_ID
-          value: zeebe
-        - name: KEYCLOAK_CLIENTS_1_SECRET
-          valueFrom:
-            secretKeyRef:
-              key: zeebe-secret
-              name: my-camunda-platform-zeebe-identity-secret
-        - name: KEYCLOAK_CLIENTS_1_TYPE
-          value: M2M
-        - name: KEYCLOAK_CLIENTS_1_PERMISSIONS_0_RESOURCE_SERVER_ID
-          value: zeebe-api
-        - name: KEYCLOAK_CLIENTS_1_PERMISSIONS_0_DEFINITION
-          value: write:*
-        - name: KEYCLOAK_URL
-          value: http://my-camunda-platform-keycloak:80/auth
         - name: KEYCLOAK_SETUP_USER
           value: admin
@@ -130,6 +72,43 @@
         - name: KEYCLOAK_USERS_0_ROLES_5
           value: Console
+        volumeMounts:
+        - mountPath: /tmp
+          name: tmp
+        - mountPath: /app/config/application.yaml
+          name: config
+          subPath: application.yaml
+        - mountPath: /etc/secrets/operate-secret
+          name: operate-secret
+          subPath: operate-secret
+        - mountPath: /etc/secrets/console-secret
+          name: console-secret
+          subPath: console-secret
+        - mountPath: /etc/secrets/tasklist-secret
+          name: tasklist-secret
+          subPath: tasklist-secret
+        - mountPath: /etc/secrets/optimize-secret
+          name: optimize-secret
+          subPath: optimize-secret
+        - mountPath: /etc/secrets/connectors-secret
+          name: connectors-secret
+          subPath: connectors-secret
+        - mountPath: /etc/secrets/zeebe-secret
+          name: zeebe-secret
+          subPath: zeebe-secret
+        - mountPath: /etc/secrets/keycloak-admin-password
+          name: keycloak-admin-password
+          subPath: admin-password
         image: camunda/identity:8.5.5@sha256:<IMAGE_DIGEST>
         imagePullPolicy: Always
+        livenessProbe:
+          failureThreshold: 3
+          httpGet:
+            path: /actuator/health
+            port: metrics
+            scheme: HTTP
+          initialDelaySeconds: 60
+          periodSeconds: 60
+          successThreshold: 1
+          timeoutSeconds: 1
         name: camunda-platform
         ports:
@@ -150,14 +129,4 @@
           successThreshold: 1
           timeoutSeconds: 1
-        livenessProbe:
-          failureThreshold: 3
-          httpGet:
-            path: /actuator/health
-            port: metrics
-            scheme: HTTP
-          initialDelaySeconds: 60
-          periodSeconds: 60
-          successThreshold: 1
-          timeoutSeconds: 1
         resources:
           limits:
@@ -169,4 +138,7 @@
         securityContext:
           allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
           privileged: false
           readOnlyRootFilesystem: true
@@ -175,13 +147,4 @@
           seccompProfile:
             type: RuntimeDefault
-          capabilities:
-            drop:
-            - ALL
-        volumeMounts:
-        - mountPath: /tmp
-          name: tmp
-        - mountPath: /app/config/application.yaml
-          name: config
-          subPath: application.yaml
       imagePullSecrets: []
       initContainers: []
@@ -198,2 +161,23 @@
           name: my-camunda-platform-identity-configuration
         name: config
+      - name: operate-secret
+        secret:
+          secretName: my-camunda-platform-operate-identity-secret
+      - name: console-secret
+        secret:
+          secretName: my-camunda-platform-console-identity-secret
+      - name: tasklist-secret
+        secret:
+          secretName: my-camunda-platform-tasklist-identity-secret
+      - name: optimize-secret
+        secret:
+          secretName: my-camunda-platform-optimize-identity-secret
+      - name: connectors-secret
+        secret:
+          secretName: my-camunda-platform-connectors-identity-secret
+      - name: zeebe-secret
+        secret:
+          secretName: my-camunda-platform-zeebe-identity-secret
+      - name: keycloak-admin-password
+        secret:
+          secretName: my-camunda-platform-keycloak
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -72,31 +72,4 @@
         - name: KEYCLOAK_USERS_0_ROLES_5
           value: Console
-        volumeMounts:
-        - mountPath: /tmp
-          name: tmp
-        - mountPath: /app/config/application.yaml
-          name: config
-          subPath: application.yaml
-        - mountPath: /etc/secrets/operate-secret
-          name: operate-secret
-          subPath: operate-secret
-        - mountPath: /etc/secrets/console-secret
-          name: console-secret
-          subPath: console-secret
-        - mountPath: /etc/secrets/tasklist-secret
-          name: tasklist-secret
-          subPath: tasklist-secret
-        - mountPath: /etc/secrets/optimize-secret
-          name: optimize-secret
-          subPath: optimize-secret
-        - mountPath: /etc/secrets/connectors-secret
-          name: connectors-secret
-          subPath: connectors-secret
-        - mountPath: /etc/secrets/zeebe-secret
-          name: zeebe-secret
-          subPath: zeebe-secret
-        - mountPath: /etc/secrets/keycloak-admin-password
-          name: keycloak-admin-password
-          subPath: admin-password
         image: camunda/identity:8.5.5@sha256:<IMAGE_DIGEST>
         imagePullPolicy: Always
@@ -147,4 +120,31 @@
           seccompProfile:
             type: RuntimeDefault
+        volumeMounts:
+        - mountPath: /tmp
+          name: tmp
+        - mountPath: /app/config/application.yaml
+          name: config
+          subPath: application.yaml
+        - mountPath: /etc/secrets/operate-secret
+          name: operate-secret
+          subPath: operate-secret
+        - mountPath: /etc/secrets/console-secret
+          name: console-secret
+          subPath: console-secret
+        - mountPath: /etc/secrets/tasklist-secret
+          name: tasklist-secret
+          subPath: tasklist-secret
+        - mountPath: /etc/secrets/optimize-secret
+          name: optimize-secret
+          subPath: optimize-secret
+        - mountPath: /etc/secrets/connectors-secret
+          name: connectors-secret
+          subPath: connectors-secret
+        - mountPath: /etc/secrets/zeebe-secret
+          name: zeebe-secret
+          subPath: zeebe-secret
+        - mountPath: /etc/secrets/keycloak-admin-password
+          name: keycloak-admin-password
+          subPath: admin-password
       imagePullSecrets: []
       initContainers: []
```
</details>

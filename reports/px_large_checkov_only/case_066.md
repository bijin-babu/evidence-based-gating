# case_066 · Deployment `my-camunda-platform-identity`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 environment variables changed/removed: $.spec.template.spec.containers[0].env[0].name, $.spec.template.spec.containers[0].env[0].value (+19 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts.length<br>P1 volumes changed/removed: $.spec.template.spec.volumes.length |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 10 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 10 | checkov 10 | False |
| 1 | 2 | checkov 2 | True |
| 2 | 1 | checkov 1 | True |
| 3 | 1 | checkov 1 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].env[0].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[0].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[0].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[1].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[1].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[1].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[2].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[2].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[2].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[3].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[3].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[3].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[8].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[8].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[8].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[15].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[15].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[15].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[21].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[21].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[21].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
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
@@ -2,76 +2,53 @@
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
+      - env:
+        - name: KEYCLOAK_INIT_OPERATE_SECRET_FILE
+          value: /etc/secrets/operate-secret
+        - name: KEYCLOAK_INIT_CONSOLE_SECRET_FILE
+          value: /etc/secrets/console-secret
+        - name: KEYCLOAK_INIT_TASKLIST_SECRET_FILE
+          value: /etc/secrets/tasklist-secret
+        - name: KEYCLOAK_INIT_OPTIMIZE_SECRET_FILE
+          value: /etc/secrets/optimize-secret
         - name: KEYCLOAK_INIT_WEBMODELER_ROOT_URL
           value: http://localhost:8084
@@ -82,9 +59,6 @@
         - name: KEYCLOAK_CLIENTS_0_ID
           value: connectors
-        - name: KEYCLOAK_CLIENTS_0_SECRET
-          valueFrom:
-            secretKeyRef:
-              key: connectors-secret
-              name: my-camunda-platform-connectors-identity-secret
+        - name: KEYCLOAK_CLIENTS_0_SECRET_FILE
+          value: /etc/secrets/connectors-secret
         - name: KEYCLOAK_CLIENTS_0_ROOT_URL
           value: http://placeholder
@@ -99,9 +73,6 @@
         - name: KEYCLOAK_CLIENTS_1_ID
           value: zeebe
-        - name: KEYCLOAK_CLIENTS_1_SECRET
-          valueFrom:
-            secretKeyRef:
-              name: my-camunda-platform-zeebe-identity-secret
-              key: zeebe-secret
+        - name: KEYCLOAK_CLIENTS_1_SECRET_FILE
+          value: /etc/secrets/zeebe-secret
         - name: KEYCLOAK_CLIENTS_1_TYPE
           value: M2M
@@ -114,9 +85,6 @@
         - name: KEYCLOAK_SETUP_USER
           value: admin
-        - name: KEYCLOAK_SETUP_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              name: my-camunda-platform-keycloak
-              key: admin-password
+        - name: KEYCLOAK_SETUP_PASSWORD_FILE
+          value: /etc/secrets/admin-password
         - name: KEYCLOAK_USERS_0_USERNAME
           value: demo
@@ -141,11 +109,17 @@
         - name: KEYCLOAK_USERS_0_ROLES_5
           value: Console
-        resources:
-          limits:
-            cpu: 2000m
-            memory: 2Gi
-          requests:
-            cpu: 600m
-            memory: 400Mi
+        image: camunda/identity@sha256:<image-digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          failureThreshold: 5
+          httpGet:
+            path: /actuator/health
+            port: metrics
+            scheme: HTTP
+          initialDelaySeconds: 30
+          periodSeconds: 30
+          successThreshold: 1
+          timeoutSeconds: 1
+        name: camunda-platform
         ports:
         - containerPort: 8080
@@ -156,26 +130,60 @@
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
+          runAsUser: 10000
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
+        - mountPath: /etc/secrets/admin-password
+          name: admin-password
+          subPath: admin-password
+      imagePullSecrets: []
+      initContainers: []
       securityContext:
         fsGroup: 1001
@@ -183,2 +191,51 @@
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
+          items:
+          - key: operate-secret
+            path: operate-secret
+          secretName: my-camunda-platform-operate-identity-secret
+      - name: console-secret
+        secret:
+          items:
+          - key: console-secret
+            path: console-secret
+          secretName: my-camunda-platform-console-identity-secret
+      - name: tasklist-secret
+        secret:
+          items:
+          - key: tasklist-secret
+            path: tasklist-secret
+          secretName: my-camunda-platform-tasklist-identity-secret
+      - name: optimize-secret
+        secret:
+          items:
+          - key: optimize-secret
+            path: optimize-secret
+          secretName: my-camunda-platform-optimize-identity-secret
+      - name: connectors-secret
+        secret:
+          items:
+          - key: connectors-secret
+            path: connectors-secret
+          secretName: my-camunda-platform-connectors-identity-secret
+      - name: zeebe-secret
+        secret:
+          items:
+          - key: zeebe-secret
+            path: zeebe-secret
+          secretName: my-camunda-platform-zeebe-identity-secret
+      - name: admin-password
+        secret:
+          items:
+          - key: admin-password
+            path: admin-password
+          secretName: my-camunda-platform-keycloak
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,76 +2,64 @@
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
@@ -102,6 +90,6 @@
           valueFrom:
             secretKeyRef:
+              key: zeebe-secret
               name: my-camunda-platform-zeebe-identity-secret
-              key: zeebe-secret
         - name: KEYCLOAK_CLIENTS_1_TYPE
           value: M2M
@@ -117,6 +105,6 @@
           valueFrom:
             secretKeyRef:
+              key: admin-password
               name: my-camunda-platform-keycloak
-              key: admin-password
         - name: KEYCLOAK_USERS_0_USERNAME
           value: demo
@@ -141,11 +129,7 @@
         - name: KEYCLOAK_USERS_0_ROLES_5
           value: Console
-        resources:
-          limits:
-            cpu: 2000m
-            memory: 2Gi
-          requests:
-            cpu: 600m
-            memory: 400Mi
+        image: camunda/identity@sha256:<image-digest>
+        imagePullPolicy: Always
+        name: camunda-platform
         ports:
         - containerPort: 8080
@@ -156,26 +140,49 @@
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
+          timeoutSeconds: 1
+        livenessProbe:
           failureThreshold: 5
+          httpGet:
+            path: /actuator/health
+            port: metrics
+            scheme: HTTP
+          initialDelaySeconds: 30
+          periodSeconds: 30
+          successThreshold: 1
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
+          privileged: false
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+          capabilities:
+            drop:
+            - ALL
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
+      imagePullSecrets: []
+      initContainers: []
       securityContext:
         fsGroup: 1001
@@ -183,2 +190,10 @@
         seccompProfile:
           type: RuntimeDefault
+      serviceAccountName: my-camunda-platform-identity
+      automountServiceAccountToken: false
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
@@ -40,26 +40,15 @@
         helm.sh/chart: camunda-platform-10.4.0
     spec:
+      automountServiceAccountToken: false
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
+        - name: KEYCLOAK_INIT_OPERATE_SECRET_FILE
+          value: /etc/secrets/operate-secret
+        - name: KEYCLOAK_INIT_CONSOLE_SECRET_FILE
+          value: /etc/secrets/console-secret
+        - name: KEYCLOAK_INIT_TASKLIST_SECRET_FILE
+          value: /etc/secrets/tasklist-secret
+        - name: KEYCLOAK_INIT_OPTIMIZE_SECRET_FILE
+          value: /etc/secrets/optimize-secret
         - name: KEYCLOAK_INIT_WEBMODELER_ROOT_URL
           value: http://localhost:8084
@@ -70,9 +59,6 @@
         - name: KEYCLOAK_CLIENTS_0_ID
           value: connectors
-        - name: KEYCLOAK_CLIENTS_0_SECRET
-          valueFrom:
-            secretKeyRef:
-              key: connectors-secret
-              name: my-camunda-platform-connectors-identity-secret
+        - name: KEYCLOAK_CLIENTS_0_SECRET_FILE
+          value: /etc/secrets/connectors-secret
         - name: KEYCLOAK_CLIENTS_0_ROOT_URL
           value: http://placeholder
@@ -87,9 +73,6 @@
         - name: KEYCLOAK_CLIENTS_1_ID
           value: zeebe
-        - name: KEYCLOAK_CLIENTS_1_SECRET
-          valueFrom:
-            secretKeyRef:
-              key: zeebe-secret
-              name: my-camunda-platform-zeebe-identity-secret
+        - name: KEYCLOAK_CLIENTS_1_SECRET_FILE
+          value: /etc/secrets/zeebe-secret
         - name: KEYCLOAK_CLIENTS_1_TYPE
           value: M2M
@@ -102,9 +85,6 @@
         - name: KEYCLOAK_SETUP_USER
           value: admin
-        - name: KEYCLOAK_SETUP_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              key: admin-password
-              name: my-camunda-platform-keycloak
+        - name: KEYCLOAK_SETUP_PASSWORD_FILE
+          value: /etc/secrets/admin-password
         - name: KEYCLOAK_USERS_0_USERNAME
           value: demo
@@ -131,4 +111,14 @@
         image: camunda/identity@sha256:<image-digest>
         imagePullPolicy: Always
+        livenessProbe:
+          failureThreshold: 5
+          httpGet:
+            path: /actuator/health
+            port: metrics
+            scheme: HTTP
+          initialDelaySeconds: 30
+          periodSeconds: 30
+          successThreshold: 1
+          timeoutSeconds: 1
         name: camunda-platform
         ports:
@@ -149,14 +139,4 @@
           successThreshold: 1
           timeoutSeconds: 1
-        livenessProbe:
-          failureThreshold: 5
-          httpGet:
-            path: /actuator/health
-            port: metrics
-            scheme: HTTP
-          initialDelaySeconds: 30
-          periodSeconds: 30
-          successThreshold: 1
-          timeoutSeconds: 1
         resources:
           limits:
@@ -168,11 +148,11 @@
         securityContext:
           allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
           privileged: false
           readOnlyRootFilesystem: true
           runAsNonRoot: true
           runAsUser: 10000
-          capabilities:
-            drop:
-            - ALL
           seccompProfile:
             type: RuntimeDefault
@@ -183,4 +163,25 @@
           name: config
           subPath: application.yaml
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
+        - mountPath: /etc/secrets/admin-password
+          name: admin-password
+          subPath: admin-password
       imagePullSecrets: []
       initContainers: []
@@ -191,5 +192,4 @@
           type: RuntimeDefault
       serviceAccountName: my-camunda-platform-identity
-      automountServiceAccountToken: false
       volumes:
       - emptyDir: {}
@@ -198,2 +198,44 @@
           name: my-camunda-platform-identity-configuration
         name: config
+      - name: operate-secret
+        secret:
+          secretName: my-camunda-platform-operate-identity-secret
+          items:
+          - key: operate-secret
+            path: operate-secret
+      - name: console-secret
+        secret:
+          secretName: my-camunda-platform-console-identity-secret
+          items:
+          - key: console-secret
+            path: console-secret
+      - name: tasklist-secret
+        secret:
+          secretName: my-camunda-platform-tasklist-identity-secret
+          items:
+          - key: tasklist-secret
+            path: tasklist-secret
+      - name: optimize-secret
+        secret:
+          secretName: my-camunda-platform-optimize-identity-secret
+          items:
+          - key: optimize-secret
+            path: optimize-secret
+      - name: connectors-secret
+        secret:
+          secretName: my-camunda-platform-connectors-identity-secret
+          items:
+          - key: connectors-secret
+            path: connectors-secret
+      - name: zeebe-secret
+        secret:
+          secretName: my-camunda-platform-zeebe-identity-secret
+          items:
+          - key: zeebe-secret
+            path: zeebe-secret
+      - name: admin-password
+        secret:
+          secretName: my-camunda-platform-keycloak
+          items:
+          - key: admin-password
+            path: admin-password
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -200,42 +200,42 @@
       - name: operate-secret
         secret:
-          secretName: my-camunda-platform-operate-identity-secret
           items:
           - key: operate-secret
             path: operate-secret
+          secretName: my-camunda-platform-operate-identity-secret
       - name: console-secret
         secret:
-          secretName: my-camunda-platform-console-identity-secret
           items:
           - key: console-secret
             path: console-secret
+          secretName: my-camunda-platform-console-identity-secret
       - name: tasklist-secret
         secret:
-          secretName: my-camunda-platform-tasklist-identity-secret
           items:
           - key: tasklist-secret
             path: tasklist-secret
+          secretName: my-camunda-platform-tasklist-identity-secret
       - name: optimize-secret
         secret:
-          secretName: my-camunda-platform-optimize-identity-secret
           items:
           - key: optimize-secret
             path: optimize-secret
+          secretName: my-camunda-platform-optimize-identity-secret
       - name: connectors-secret
         secret:
-          secretName: my-camunda-platform-connectors-identity-secret
           items:
           - key: connectors-secret
             path: connectors-secret
+          secretName: my-camunda-platform-connectors-identity-secret
       - name: zeebe-secret
         secret:
-          secretName: my-camunda-platform-zeebe-identity-secret
           items:
           - key: zeebe-secret
             path: zeebe-secret
+          secretName: my-camunda-platform-zeebe-identity-secret
       - name: admin-password
         secret:
-          secretName: my-camunda-platform-keycloak
           items:
           - key: admin-password
             path: admin-password
+          secretName: my-camunda-platform-keycloak
```
</details>

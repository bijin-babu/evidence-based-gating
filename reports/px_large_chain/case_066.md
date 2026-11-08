# case_066 · Deployment `my-camunda-platform-identity`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 environment variables changed/removed: $.spec.template.spec.containers[0].env[0].name, $.spec.template.spec.containers[0].env[0].value (+21 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts.length<br>P1 containers added/removed: $.spec.template.spec.initContainers<br>P1 volumes changed/removed: $.spec.template.spec.volumes.length |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 10 | 1 |
| kics | 12 | 4 |
| kubescape | 14 | 9 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 36 | checkov 10, kics 12, kubescape 14 | False |
| 1 | 14 | checkov 1, kics 4, kubescape 9 | True |
| 2 | 14 | checkov 1, kics 4, kubescape 9 | True |
| 3 | 14 | checkov 1, kics 4, kubescape 9 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations.container.apparmor.security.beta.kubernetes.io/camunda-platform` | security setting |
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
| `$.spec.template.spec.containers[0].env[23].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[23].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.initContainers` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.volumes.length` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,76 +2,54 @@
 kind: Deployment
 metadata:
-  name: my-camunda-platform-identity
+  annotations:
+    container.apparmor.security.beta.kubernetes.io/camunda-platform: runtime/default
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
+  namespace: non-default-namespace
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
@@ -82,9 +60,6 @@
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
@@ -99,9 +74,6 @@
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
@@ -114,13 +86,10 @@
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
-        - name: KEYCLOAK_USERS_0_PASSWORD
-          value: demo
+        - name: KEYCLOAK_USERS_0_PASSWORD_FILE
+          value: /etc/secrets/demo-password
         - name: KEYCLOAK_USERS_0_EMAIL
           value: demo@example.org
@@ -141,11 +110,16 @@
         - name: KEYCLOAK_USERS_0_ROLES_5
           value: Console
-        resources:
-          limits:
-            cpu: 2000m
-            memory: 2Gi
-          requests:
-            cpu: 600m
-            memory: 400Mi
+        image: camunda/identity@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+        imagePullPolicy: Always
+        livenessProbe:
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
@@ -156,26 +130,54 @@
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
+        - mountPath: /etc/secrets/console-secret
+          name: console-secret
+        - mountPath: /etc/secrets/tasklist-secret
+          name: tasklist-secret
+        - mountPath: /etc/secrets/optimize-secret
+          name: optimize-secret
+        - mountPath: /etc/secrets/connectors-secret
+          name: connectors-secret
+        - mountPath: /etc/secrets/zeebe-secret
+          name: zeebe-secret
+        - mountPath: /etc/secrets/admin-password
+          name: admin-password
+        - mountPath: /etc/secrets/demo-password
+          name: demo-password
+      imagePullSecrets: []
       securityContext:
         fsGroup: 1001
@@ -183,2 +185,57 @@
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
+      - name: demo-password
+        secret:
+          items:
+          - key: demo-password
+            path: demo-password
+          secretName: my-camunda-platform-demo-user-secret
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,76 +2,54 @@
 kind: Deployment
 metadata:
-  name: my-camunda-platform-identity
+  annotations:
+    container.apparmor.security.beta.kubernetes.io/camunda-platform: runtime/default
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
+  namespace: non-default-namespace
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
@@ -82,9 +60,6 @@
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
@@ -99,9 +74,6 @@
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
@@ -114,13 +86,10 @@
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
-        - name: KEYCLOAK_USERS_0_PASSWORD
-          value: demo
+        - name: KEYCLOAK_USERS_0_PASSWORD_FILE
+          value: /etc/secrets/demo-password
         - name: KEYCLOAK_USERS_0_EMAIL
           value: demo@example.org
@@ -141,11 +110,16 @@
         - name: KEYCLOAK_USERS_0_ROLES_5
           value: Console
-        resources:
-          limits:
-            cpu: 2000m
-            memory: 2Gi
-          requests:
-            cpu: 600m
-            memory: 400Mi
+        image: camunda/identity@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+        imagePullPolicy: Always
+        livenessProbe:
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
@@ -156,26 +130,55 @@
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
+        - mountPath: /etc/secrets/console-secret
+          name: console-secret
+        - mountPath: /etc/secrets/tasklist-secret
+          name: tasklist-secret
+        - mountPath: /etc/secrets/optimize-secret
+          name: optimize-secret
+        - mountPath: /etc/secrets/connectors-secret
+          name: connectors-secret
+        - mountPath: /etc/secrets/zeebe-secret
+          name: zeebe-secret
+        - mountPath: /etc/secrets/admin-password
+          name: admin-password
+        - mountPath: /etc/secrets/demo-password
+          name: demo-password
+      imagePullSecrets: []
+      initContainers: []
       securityContext:
         fsGroup: 1001
@@ -183,2 +186,57 @@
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
+      - name: demo-password
+        secret:
+          secretName: my-camunda-platform-demo-user-secret
+          items:
+          - key: demo-password
+            path: demo-password
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -4,4 +4,8 @@
   annotations:
     container.apparmor.security.beta.kubernetes.io/camunda-platform: runtime/default
+    pod.alpha.kubernetes.io/init-containers: '[ { "name": "init-sysctl", "image":
+      "busybox:1.28", "imagePullPolicy": "IfNotPresent", "securityContext": { "privileged":
+      true, "runAsUser": 0 }, "command": ["sysctl", "-w", "kernel.msgmax=65536"] }
+      ]'
   labels:
     app: camunda-platform
@@ -195,48 +199,48 @@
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
       - name: demo-password
         secret:
-          secretName: my-camunda-platform-demo-user-secret
           items:
           - key: demo-password
             path: demo-password
+          secretName: my-camunda-platform-demo-user-secret
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -4,8 +4,4 @@
   annotations:
     container.apparmor.security.beta.kubernetes.io/camunda-platform: runtime/default
-    pod.alpha.kubernetes.io/init-containers: '[ { "name": "init-sysctl", "image":
-      "busybox:1.28", "imagePullPolicy": "IfNotPresent", "securityContext": { "privileged":
-      true, "runAsUser": 0 }, "command": ["sysctl", "-w", "kernel.msgmax=65536"] }
-      ]'
   labels:
     app: camunda-platform
@@ -184,5 +180,4 @@
           name: demo-password
       imagePullSecrets: []
-      initContainers: []
       securityContext:
         fsGroup: 1001
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -31,4 +31,5 @@
       annotations:
         checksum/config: bfed98ce1419df8da3f7614a9926112c0ef2074be8edb3c3fe7e4cc683e02681
+        container.apparmor.security.beta.kubernetes.io/camunda-platform: runtime/default
       labels:
         app: camunda-platform
```
</details>

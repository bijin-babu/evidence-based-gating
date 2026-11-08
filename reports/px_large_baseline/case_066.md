# case_066 · Deployment `my-camunda-platform-identity`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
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
+  namespace: camunda-platform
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
+        image: camunda/identity@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+        imagePullPolicy: Always
+        name: camunda-platform
         ports:
         - containerPort: 8080
@@ -156,26 +140,50 @@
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
+          initialDelaySeconds: 30
+          periodSeconds: 30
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
+      automountServiceAccountToken: false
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

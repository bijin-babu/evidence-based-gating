# case_032 · Deployment `my-datahub-datahub-frontend`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts<br>P1 volumes changed/removed: $.spec.template.spec.volumes |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.cpu` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.volumes` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,11 +2,12 @@
 kind: Deployment
 metadata:
+  labels:
+    app.kubernetes.io/instance: my-datahub
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: datahub-frontend
+    app.kubernetes.io/version: v0.13.1
+    helm.sh/chart: datahub-frontend-0.2.159
   name: my-datahub-datahub-frontend
-  labels:
-    helm.sh/chart: datahub-frontend-0.2.159
-    app.kubernetes.io/name: datahub-frontend
-    app.kubernetes.io/instance: my-datahub
-    app.kubernetes.io/version: v0.13.1
-    app.kubernetes.io/managed-by: Helm
+  namespace: my-namespace
 spec:
   replicas: 1
@@ -14,46 +15,17 @@
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-datahub
       app.kubernetes.io/name: datahub-frontend
-      app.kubernetes.io/instance: my-datahub
   template:
     metadata:
-      annotations: null
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
+        app.kubernetes.io/instance: my-datahub
         app.kubernetes.io/name: datahub-frontend
-        app.kubernetes.io/instance: my-datahub
     spec:
-      terminationGracePeriodSeconds: 150
-      serviceAccountName: my-datahub-datahub-frontend
-      securityContext: {}
-      volumes: null
-      initContainers: null
+      automountServiceAccountToken: false
       containers:
-      - name: datahub-frontend
-        securityContext: {}
-        image: docker.io/acryldata/datahub-frontend-react:v0.14.0.2
-        imagePullPolicy: IfNotPresent
-        lifecycle: {}
-        ports:
-        - name: http
-          containerPort: 9002
-          protocol: TCP
-        - name: jmx
-          containerPort: 4318
-          protocol: TCP
-        livenessProbe:
-          httpGet:
-            path: /admin
-            port: http
-          initialDelaySeconds: 60
-          periodSeconds: 30
-          failureThreshold: 4
-        readinessProbe:
-          httpGet:
-            path: /admin
-            port: http
-          initialDelaySeconds: 60
-          periodSeconds: 30
-          failureThreshold: 4
-        env:
+      - env:
         - name: ENABLE_PROMETHEUS
           value: 'true'
@@ -65,6 +37,6 @@
           valueFrom:
             secretKeyRef:
+              key: datahub.gms.secret
               name: my-datahub-gms-secret
-              key: datahub.gms.secret
         - name: DATAHUB_APP_VERSION
           value: '1.0'
@@ -98,13 +70,65 @@
           valueFrom:
             secretKeyRef:
+              key: system_client_secret
               name: datahub-auth-secrets
-              key: system_client_secret
         - name: AUTH_SESSION_TTL_HOURS
           value: '24'
-        volumeMounts: null
+        image: docker.io/acryldata/datahub-frontend-react@sha256:abcdef1234567890
+        imagePullPolicy: Always
+        lifecycle: {}
+        livenessProbe:
+          failureThreshold: 4
+          httpGet:
+            path: /admin
+            port: http
+          initialDelaySeconds: 60
+          periodSeconds: 30
+        name: datahub-frontend
+        ports:
+        - containerPort: 9002
+          name: http
+          protocol: TCP
+        - containerPort: 4318
+          name: jmx
+          protocol: TCP
+        readinessProbe:
+          failureThreshold: 4
+          httpGet:
+            path: /admin
+            port: http
+          initialDelaySeconds: 60
+          periodSeconds: 30
         resources:
           limits:
+            cpu: 500m
             memory: 1400Mi
           requests:
             cpu: 100m
             memory: 512Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
+        volumeMounts:
+        - name: datahub-secret
+          mountPath: /etc/datahub/secret
+          readOnly: true
+        - name: system-client-secret
+          mountPath: /etc/datahub/system-client-secret
+          readOnly: true
+      initContainers: null
+      securityContext:
+        runAsUser: 1000
+      serviceAccountName: my-datahub-datahub-frontend
+      terminationGracePeriodSeconds: 150
+      volumes:
+      - name: datahub-secret
+        secret:
+          secretName: my-datahub-gms-secret
+      - name: system-client-secret
+        secret:
+          secretName: datahub-auth-secrets
```

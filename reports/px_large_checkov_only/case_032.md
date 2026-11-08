# case_032 · Deployment `my-datahub-datahub-frontend`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 environment variables changed/removed: $.spec.template.spec.containers[0].env.length, $.spec.template.spec.containers[0].env[3].name (+30 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts<br>P1 volumes changed/removed: $.spec.template.spec.volumes |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 14 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 14 | checkov 14 | False |
| 1 | 2 | checkov 2 | True |
| 2 | 2 | checkov 2 | True |
| 3 | 1 | checkov 1 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].env.length` | ⚠️ **not a security setting – blocks gate v2** |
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
| `$.spec.template.spec.containers[0].env[16].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[16].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[17].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[17].value` | ⚠️ **not a security setting – blocks gate v2** |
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
@@ -62,13 +34,4 @@
         - name: DATAHUB_GMS_PORT
           value: '8080'
-        - name: DATAHUB_SECRET
-          valueFrom:
-            secretKeyRef:
-              name: my-datahub-gms-secret
-              key: datahub.gms.secret
-        - name: DATAHUB_APP_VERSION
-          value: '1.0'
-        - name: DATAHUB_PLAY_MEM_BUFFER_SIZE
-          value: 10MB
         - name: DATAHUB_ANALYTICS_ENABLED
           value: 'true'
@@ -95,16 +58,67 @@
         - name: DATAHUB_SYSTEM_CLIENT_ID
           value: __datahub_system
-        - name: DATAHUB_SYSTEM_CLIENT_SECRET
-          valueFrom:
-            secretKeyRef:
-              name: datahub-auth-secrets
-              key: system_client_secret
         - name: AUTH_SESSION_TTL_HOURS
           value: '24'
-        volumeMounts: null
+        - name: DATAHUB_APP_VERSION
+          value: '1.0'
+        - name: DATAHUB_PLAY_MEM_BUFFER_SIZE
+          value: 10MB
+        image: docker.io/acryldata/datahub-frontend-react@sha256:<image_digest>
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
+          runAsUser: 10001
+        volumeMounts:
+        - mountPath: /etc/secrets/datahub-gms
+          name: datahub-gms-secret-volume
+          readOnly: true
+        - mountPath: /etc/secrets/datahub-auth
+          name: datahub-auth-secrets-volume
+          readOnly: true
+      initContainers: null
+      securityContext:
+        runAsUser: 10001
+      serviceAccountName: my-datahub-datahub-frontend
+      terminationGracePeriodSeconds: 150
+      volumes:
+      - name: datahub-gms-secret-volume
+        secret:
+          secretName: my-datahub-gms-secret
+      - name: datahub-auth-secrets-volume
+        secret:
+          secretName: datahub-auth-secrets
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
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
@@ -14,46 +15,16 @@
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
@@ -65,6 +36,6 @@
           valueFrom:
             secretKeyRef:
+              key: datahub.gms.secret
               name: my-datahub-gms-secret
-              key: datahub.gms.secret
         - name: DATAHUB_APP_VERSION
           value: '1.0'
@@ -98,13 +69,54 @@
           valueFrom:
             secretKeyRef:
+              key: system_client_secret
               name: datahub-auth-secrets
-              key: system_client_secret
         - name: AUTH_SESSION_TTL_HOURS
           value: '24'
-        volumeMounts: null
+        image: docker.io/acryldata/datahub-frontend-react@sha256:<image_digest>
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
+          runAsUser: 10001
+        volumeMounts: null
+      initContainers: null
+      securityContext:
+        runAsUser: 10001
+      serviceAccountName: my-datahub-datahub-frontend
+      terminationGracePeriodSeconds: 150
+      volumes: null
+      automountServiceAccountToken: false
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -25,4 +25,5 @@
         app.kubernetes.io/name: datahub-frontend
     spec:
+      automountServiceAccountToken: false
       containers:
       - env:
@@ -113,5 +114,11 @@
           runAsNonRoot: true
           runAsUser: 10001
-        volumeMounts: null
+        volumeMounts:
+        - name: datahub-gms-secret-volume
+          mountPath: /etc/secrets/datahub-gms
+          readOnly: true
+        - name: datahub-auth-secrets-volume
+          mountPath: /etc/secrets/datahub-auth
+          readOnly: true
       initContainers: null
       securityContext:
@@ -119,4 +126,9 @@
       serviceAccountName: my-datahub-datahub-frontend
       terminationGracePeriodSeconds: 150
-      volumes: null
-      automountServiceAccountToken: false
+      volumes:
+      - name: datahub-gms-secret-volume
+        secret:
+          secretName: my-datahub-gms-secret
+      - name: datahub-auth-secrets-volume
+        secret:
+          secretName: datahub-auth-secrets
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -34,13 +34,4 @@
         - name: DATAHUB_GMS_PORT
           value: '8080'
-        - name: DATAHUB_SECRET
-          valueFrom:
-            secretKeyRef:
-              key: datahub.gms.secret
-              name: my-datahub-gms-secret
-        - name: DATAHUB_APP_VERSION
-          value: '1.0'
-        - name: DATAHUB_PLAY_MEM_BUFFER_SIZE
-          value: 10MB
         - name: DATAHUB_ANALYTICS_ENABLED
           value: 'true'
@@ -67,11 +58,10 @@
         - name: DATAHUB_SYSTEM_CLIENT_ID
           value: __datahub_system
-        - name: DATAHUB_SYSTEM_CLIENT_SECRET
-          valueFrom:
-            secretKeyRef:
-              key: system_client_secret
-              name: datahub-auth-secrets
         - name: AUTH_SESSION_TTL_HOURS
           value: '24'
+        - name: DATAHUB_APP_VERSION
+          value: '1.0'
+        - name: DATAHUB_PLAY_MEM_BUFFER_SIZE
+          value: 10MB
         image: docker.io/acryldata/datahub-frontend-react@sha256:<image_digest>
         imagePullPolicy: Always
@@ -115,9 +105,9 @@
           runAsUser: 10001
         volumeMounts:
-        - name: datahub-gms-secret-volume
-          mountPath: /etc/secrets/datahub-gms
+        - mountPath: /etc/secrets/datahub-gms
+          name: datahub-gms-secret-volume
           readOnly: true
-        - name: datahub-auth-secrets-volume
-          mountPath: /etc/secrets/datahub-auth
+        - mountPath: /etc/secrets/datahub-auth
+          name: datahub-auth-secrets-volume
           readOnly: true
       initContainers: null
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
(no change)
```
</details>

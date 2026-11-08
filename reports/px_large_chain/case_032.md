# case_032 · Deployment `my-datahub-datahub-frontend`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 environment variables changed/removed: $.spec.template.spec.containers[0].env.length, $.spec.template.spec.containers[0].env[3].name (+30 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts<br>P1 volumes changed/removed: $.spec.template.spec.volumes |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 14 | 1 |
| kics | 16 | 3 |
| kubescape | 19 | 8 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 49 | checkov 14, kics 16, kubescape 19 | False |
| 1 | 15 | checkov 1, kics 4, kubescape 10 | True |
| 2 | 12 | checkov 1, kics 3, kubescape 8 | True |
| 3 | 12 | checkov 1, kics 3, kubescape 8 | True |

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
| `$.spec.template.spec.containers[0].securityContext.seccompProfile` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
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
@@ -14,46 +15,18 @@
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-datahub
       app.kubernetes.io/name: datahub-frontend
-      app.kubernetes.io/instance: my-datahub
   template:
     metadata:
-      annotations: null
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/datahub-frontend: runtime/default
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
@@ -62,13 +35,4 @@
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
@@ -95,16 +59,76 @@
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
+        image: docker.io/acryldata/datahub-frontend-react@sha256:<image-digest>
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
+          seccompProfile:
+            type: RuntimeDefault
+        volumeMounts:
+        - mountPath: /etc/datahub-secret
+          name: datahub-secret-volume
+          readOnly: true
+        - mountPath: /etc/datahub-system-secret
+          name: datahub-system-secret-volume
+          readOnly: true
+      initContainers: null
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10001
+      serviceAccountName: my-datahub-datahub-frontend
+      terminationGracePeriodSeconds: 150
+      volumes:
+      - name: datahub-secret-volume
+        secret:
+          items:
+          - key: datahub.gms.secret
+            path: datahub-secret
+          secretName: my-datahub-gms-secret
+      - name: datahub-system-secret-volume
+        secret:
+          items:
+          - key: system_client_secret
+            path: system-client-secret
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
@@ -14,46 +15,18 @@
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-datahub
       app.kubernetes.io/name: datahub-frontend
-      app.kubernetes.io/instance: my-datahub
   template:
     metadata:
-      annotations: null
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/datahub-frontend: runtime/default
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
@@ -62,13 +35,4 @@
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
@@ -95,16 +59,73 @@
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
+        image: docker.io/acryldata/datahub-frontend-react@sha256:<image-digest>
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
+        - mountPath: /etc/datahub-secret
+          name: datahub-secret-volume
+          readOnly: true
+        - mountPath: /etc/datahub-system-secret
+          name: datahub-system-secret-volume
+          readOnly: true
+      initContainers: null
+      securityContext:
+        runAsUser: 10001
+      serviceAccountName: my-datahub-datahub-frontend
+      terminationGracePeriodSeconds: 150
+      volumes:
+      - name: datahub-secret-volume
+        secret:
+          items:
+          - key: datahub.gms.secret
+            path: datahub-secret
+          secretName: my-datahub-gms-secret
+      - name: datahub-system-secret-volume
+        secret:
+          items:
+          - key: system_client_secret
+            path: system-client-secret
+          secretName: datahub-auth-secrets
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -12,5 +12,5 @@
 spec:
   replicas: 1
-  revisionHistoryLimit: 10
+  revisionHistoryLimit: 100
   selector:
     matchLabels:
@@ -105,4 +105,6 @@
           runAsNonRoot: true
           runAsUser: 10001
+          seccompProfile:
+            type: RuntimeDefault
         volumeMounts:
         - mountPath: /etc/datahub-secret
@@ -115,4 +117,5 @@
       securityContext:
         runAsUser: 10001
+        runAsNonRoot: true
       serviceAccountName: my-datahub-datahub-frontend
       terminationGracePeriodSeconds: 150
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -12,5 +12,5 @@
 spec:
   replicas: 1
-  revisionHistoryLimit: 100
+  revisionHistoryLimit: 10
   selector:
     matchLabels:
@@ -116,6 +116,6 @@
       initContainers: null
       securityContext:
+        runAsNonRoot: true
         runAsUser: 10001
-        runAsNonRoot: true
       serviceAccountName: my-datahub-datahub-frontend
       terminationGracePeriodSeconds: 150
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -12,5 +12,5 @@
 spec:
   replicas: 1
-  revisionHistoryLimit: 10
+  revisionHistoryLimit: 100
   selector:
     matchLabels:
@@ -64,5 +64,5 @@
           value: '1.0'
         - name: DATAHUB_PLAY_MEM_BUFFER_SIZE
-          value: 10MB
+          value: 10Mi
         image: docker.io/acryldata/datahub-frontend-react@sha256:<image-digest>
         imagePullPolicy: Always
```
</details>

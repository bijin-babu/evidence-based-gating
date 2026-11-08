# case_125 · Deployment `my-lemmy-pictrs`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 changed outside security settings: $.spec.strategy.rollingUpdate, $.spec.strategy.type<br>P1 environment variables changed/removed: $.spec.template.spec.containers[0].env.length, $.spec.template.spec.containers[0].env[0].name (+10 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts.length<br>P1 volumes changed/removed: $.spec.template.spec.volumes.length |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 15 | 1 |
| kics | 19 | 4 |
| kubescape | 23 | 7 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 57 | checkov 15, kics 19, kubescape 23 | False |
| 1 | 18 | checkov 2, kics 6, kubescape 10 | True |
| 2 | 15 | checkov 2, kics 5, kubescape 8 | True |
| 3 | 12 | checkov 1, kics 4, kubescape 7 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations` | security setting |
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.strategy.rollingUpdate` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.strategy.type` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].env.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[0].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[0].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[0].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[1].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[1].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[2].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[2].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[3].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[4].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[4].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].envFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |
| `$.spec.template.spec.volumes.length` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,43 +2,40 @@
 kind: Deployment
 metadata:
+  annotations:
+    container.apparmor.security.beta.kubernetes.io/pictrs: runtime/default
+  labels:
+    app.kubernetes.io/component: pictrs
+    app.kubernetes.io/instance: my-lemmy
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: lemmy
+    app.kubernetes.io/version: 0.19.5
+    helm.sh/chart: lemmy-0.5.8
   name: my-lemmy-pictrs
-  labels:
-    helm.sh/chart: lemmy-0.5.8
-    app.kubernetes.io/name: lemmy
-    app.kubernetes.io/instance: my-lemmy
-    app.kubernetes.io/version: 0.19.5
-    app.kubernetes.io/managed-by: Helm
-    app.kubernetes.io/component: pictrs
+  namespace: my-namespace
 spec:
   replicas: 1
-  strategy:
-    type: Recreate
   selector:
     matchLabels:
+      app.kubernetes.io/component: pictrs
+      app.kubernetes.io/instance: my-lemmy
       app.kubernetes.io/name: lemmy
-      app.kubernetes.io/instance: my-lemmy
-      app.kubernetes.io/component: pictrs
+  strategy:
+    rollingUpdate:
+      maxSurge: 1
+      maxUnavailable: 0
+    type: RollingUpdate
   template:
     metadata:
       annotations:
         checksum/config: e8f4b58277ded1f72aa7e45d2248a4bbd9580b3d7a5966aa2f17ad1b3756ca18
+        seccomp.security.alpha.kubernetes.io/pod: docker/default
       labels:
+        app.kubernetes.io/component: pictrs
+        app.kubernetes.io/instance: my-lemmy
         app.kubernetes.io/name: lemmy
-        app.kubernetes.io/instance: my-lemmy
-        app.kubernetes.io/component: pictrs
     spec:
-      serviceAccountName: default
-      securityContext: {}
+      automountServiceAccountToken: false
       containers:
-      - name: pictrs
-        securityContext: {}
-        image: asonix/pictrs:0.4.0-beta.19
-        imagePullPolicy: IfNotPresent
-        env:
-        - name: PICTRS__API_KEY
-          valueFrom:
-            secretKeyRef:
-              name: my-lemmy
-              key: pictrs_apikey
+      - env:
         - name: PICTRS__MEDIA__GIF__MAX_AREA
           value: '65536'
@@ -51,19 +48,34 @@
         - name: PICTRS__MEDIA__VIDEO_CODEC
           value: vp9
-        envFrom:
-        - secretRef:
-            name: my-lemmy-pictrs
-        ports:
-        - name: http
-          containerPort: 8080
-          protocol: TCP
+        image: asonix/pictrs@sha256:<digest>
+        imagePullPolicy: Always
         livenessProbe:
           httpGet:
             path: /healthz
             port: http
+        name: pictrs
+        ports:
+        - containerPort: 8080
+          name: http
+          protocol: TCP
         readinessProbe:
           httpGet:
             path: /healthz
             port: http
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
         startupProbe:
           httpGet:
@@ -71,13 +83,29 @@
             port: http
         volumeMounts:
-        - name: data
-          mountPath: /mnt/database
+        - mountPath: /mnt/database
+          name: data
           subPath: database
-        - name: data
-          mountPath: /mnt/media
+        - mountPath: /mnt/media
+          name: data
           subPath: media
-        resources: {}
+        - mountPath: /etc/secrets/pictrs_apikey
+          name: pictrs-apikey-volume
+          subPath: pictrs_apikey
+        - mountPath: /etc/secrets/my-lemmy-pictrs
+          name: my-lemmy-pictrs-volume
+          subPath: my-lemmy-pictrs
+      securityContext:
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: default
       volumes:
       - name: data
         persistentVolumeClaim:
           claimName: my-lemmy-pictrs
+      - name: pictrs-apikey-volume
+        secret:
+          secretName: my-lemmy
+      - name: my-lemmy-pictrs-volume
+        secret:
+          secretName: my-lemmy-pictrs
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,43 +2,43 @@
 kind: Deployment
 metadata:
+  labels:
+    app.kubernetes.io/component: pictrs
+    app.kubernetes.io/instance: my-lemmy
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: lemmy
+    app.kubernetes.io/version: 0.19.5
+    helm.sh/chart: lemmy-0.5.8
   name: my-lemmy-pictrs
-  labels:
-    helm.sh/chart: lemmy-0.5.8
-    app.kubernetes.io/name: lemmy
-    app.kubernetes.io/instance: my-lemmy
-    app.kubernetes.io/version: 0.19.5
-    app.kubernetes.io/managed-by: Helm
-    app.kubernetes.io/component: pictrs
+  namespace: my-namespace
 spec:
   replicas: 1
-  strategy:
-    type: Recreate
   selector:
     matchLabels:
+      app.kubernetes.io/component: pictrs
+      app.kubernetes.io/instance: my-lemmy
       app.kubernetes.io/name: lemmy
-      app.kubernetes.io/instance: my-lemmy
-      app.kubernetes.io/component: pictrs
+  strategy:
+    type: RollingUpdate
+    rollingUpdate:
+      maxSurge: 1
+      maxUnavailable: 0
   template:
     metadata:
       annotations:
         checksum/config: e8f4b58277ded1f72aa7e45d2248a4bbd9580b3d7a5966aa2f17ad1b3756ca18
+        seccomp.security.alpha.kubernetes.io/pod: docker/default
       labels:
+        app.kubernetes.io/component: pictrs
+        app.kubernetes.io/instance: my-lemmy
         app.kubernetes.io/name: lemmy
-        app.kubernetes.io/instance: my-lemmy
-        app.kubernetes.io/component: pictrs
     spec:
-      serviceAccountName: default
-      securityContext: {}
+      automountServiceAccountToken: false
       containers:
-      - name: pictrs
-        securityContext: {}
-        image: asonix/pictrs:0.4.0-beta.19
-        imagePullPolicy: IfNotPresent
-        env:
+      - env:
         - name: PICTRS__API_KEY
           valueFrom:
             secretKeyRef:
+              key: pictrs_apikey
               name: my-lemmy
-              key: pictrs_apikey
         - name: PICTRS__MEDIA__GIF__MAX_AREA
           value: '65536'
@@ -54,16 +54,34 @@
         - secretRef:
             name: my-lemmy-pictrs
-        ports:
-        - name: http
-          containerPort: 8080
-          protocol: TCP
+        image: asonix/pictrs@sha256:<digest>
+        imagePullPolicy: Always
         livenessProbe:
           httpGet:
             path: /healthz
             port: http
+        name: pictrs
+        ports:
+        - containerPort: 8080
+          name: http
+          protocol: TCP
         readinessProbe:
           httpGet:
             path: /healthz
             port: http
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
         startupProbe:
           httpGet:
@@ -71,11 +89,13 @@
             port: http
         volumeMounts:
-        - name: data
-          mountPath: /mnt/database
+        - mountPath: /mnt/database
+          name: data
           subPath: database
-        - name: data
-          mountPath: /mnt/media
+        - mountPath: /mnt/media
+          name: data
           subPath: media
-        resources: {}
+      securityContext:
+        runAsUser: 10001
+      serviceAccountName: default
       volumes:
       - name: data
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -19,8 +19,8 @@
       app.kubernetes.io/name: lemmy
   strategy:
-    type: RollingUpdate
     rollingUpdate:
       maxSurge: 1
       maxUnavailable: 0
+    type: RollingUpdate
   template:
     metadata:
@@ -36,9 +36,4 @@
       containers:
       - env:
-        - name: PICTRS__API_KEY
-          valueFrom:
-            secretKeyRef:
-              key: pictrs_apikey
-              name: my-lemmy
         - name: PICTRS__MEDIA__GIF__MAX_AREA
           value: '65536'
@@ -95,6 +90,11 @@
           name: data
           subPath: media
+        - mountPath: /etc/secrets/pictrs_apikey
+          name: pictrs-apikey-volume
+          subPath: pictrs_apikey
       securityContext:
         runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccountName: default
       volumes:
@@ -102,2 +102,5 @@
         persistentVolumeClaim:
           claimName: my-lemmy-pictrs
+      - name: pictrs-apikey-volume
+        secret:
+          secretName: my-lemmy
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -2,4 +2,6 @@
 kind: Deployment
 metadata:
+  annotations:
+    container.apparmor.security.beta.kubernetes.io/pictrs: runtime/default
   labels:
     app.kubernetes.io/component: pictrs
@@ -46,7 +48,4 @@
         - name: PICTRS__MEDIA__VIDEO_CODEC
           value: vp9
-        envFrom:
-        - secretRef:
-            name: my-lemmy-pictrs
         image: asonix/pictrs@sha256:<digest>
         imagePullPolicy: Always
@@ -93,4 +92,7 @@
           name: pictrs-apikey-volume
           subPath: pictrs_apikey
+        - mountPath: /etc/secrets/my-lemmy-pictrs
+          name: my-lemmy-pictrs-volume
+          subPath: my-lemmy-pictrs
       securityContext:
         runAsUser: 10001
@@ -105,2 +107,5 @@
         secret:
           secretName: my-lemmy
+      - name: my-lemmy-pictrs-volume
+        secret:
+          secretName: my-lemmy-pictrs
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -110,2 +110,3 @@
         secret:
           secretName: my-lemmy-pictrs
+status: {}
```
</details>

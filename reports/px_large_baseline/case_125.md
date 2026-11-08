# case_125 · Deployment `my-lemmy-pictrs`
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
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,43 +2,45 @@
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
+  namespace: custom-namespace
 spec:
   replicas: 1
+  selector:
+    matchLabels:
+      app.kubernetes.io/component: pictrs
+      app.kubernetes.io/instance: my-lemmy
+      app.kubernetes.io/name: lemmy
   strategy:
     type: Recreate
-  selector:
-    matchLabels:
-      app.kubernetes.io/name: lemmy
-      app.kubernetes.io/instance: my-lemmy
-      app.kubernetes.io/component: pictrs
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
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 1000
+        seccompProfile:
+          type: RuntimeDefault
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
@@ -54,16 +56,31 @@
         - secretRef:
             name: my-lemmy-pictrs
-        ports:
-        - name: http
-          containerPort: 8080
-          protocol: TCP
+        image: asonix/pictrs@sha256:<image_digest>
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
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
         startupProbe:
           httpGet:
@@ -71,11 +88,11 @@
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
+      serviceAccountName: default
       volumes:
       - name: data
```

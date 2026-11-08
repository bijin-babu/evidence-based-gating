# case_140 · Deployment `my-okteto-defaultbackend`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,35 +2,40 @@
 kind: Deployment
 metadata:
-  name: my-okteto-defaultbackend
+  annotations:
+    secret.reloader.stakater.com/reload: default-ssl-certificate-selfsigned,okteto-cloud-secret
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
   labels:
     app.kubernetes.io/component: default-backend
-    app.kubernetes.io/part-of: okteto
-    app.kubernetes.io/name: my-okteto-defaultbackend
-    helm.sh/chart: okteto-1.24.2
     app.kubernetes.io/instance: my-okteto
     app.kubernetes.io/managed-by: Helm
-  annotations:
-    secret.reloader.stakater.com/reload: default-ssl-certificate-selfsigned,okteto-cloud-secret
+    app.kubernetes.io/name: my-okteto-defaultbackend
+    app.kubernetes.io/part-of: okteto
+    helm.sh/chart: okteto-1.24.2
+  name: my-okteto-defaultbackend
+  namespace: custom-namespace
 spec:
-  strategy:
-    type: RollingUpdate
-    rollingUpdate:
-      maxSurge: 0
   replicas: 2
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-okteto
       app.kubernetes.io/name: my-okteto-defaultbackend
-      app.kubernetes.io/instance: my-okteto
+  strategy:
+    rollingUpdate:
+      maxSurge: 0
+    type: RollingUpdate
   template:
     metadata:
-      labels:
-        app.kubernetes.io/name: my-okteto-defaultbackend
-        app.kubernetes.io/instance: my-okteto
-        app.kubernetes.io/component: defaultbackend
-        app.kubernetes.io/part-of: okteto
       annotations:
         checksum/configmap: bd70de4e79fc57f9152cf57a13d8864867a239b21c406dc943f04970ffdad8a1
         checksum/secrets: 71408bd85c6f39573c64d9b48ab218c8f67961c4d8658923454ff8bd96d7caa3
+      labels:
+        app.kubernetes.io/component: defaultbackend
+        app.kubernetes.io/instance: my-okteto
+        app.kubernetes.io/name: my-okteto-defaultbackend
+        app.kubernetes.io/part-of: okteto
     spec:
+      securityContext:
+        seccompProfile:
+          type: RuntimeDefault
       affinity:
         nodeAffinity:
@@ -43,6 +48,5 @@
         podAntiAffinity:
           preferredDuringSchedulingIgnoredDuringExecution:
-          - weight: 100
-            podAffinityTerm:
+          - podAffinityTerm:
               labelSelector:
                 matchExpressions:
@@ -52,7 +56,55 @@
                   - my-okteto-defaultbackend
               topologyKey: kubernetes.io/hostname
+            weight: 100
+      containers:
+      - env: null
+        envFrom:
+        - configMapRef:
+            name: my-okteto
+        - secretRef:
+            name: my-okteto
+        - secretRef:
+            name: okteto-cloud-secret
+            optional: true
+        image: okteto/backend@sha256:1234567890abcdef1234567890abcdef1234567890abcdef1234567890abcdef
+        imagePullPolicy: Always
+        livenessProbe:
+          failureThreshold: 3
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 3
+          periodSeconds: 3
+          timeoutSeconds: 10
+        name: default-backend
+        ports:
+        - containerPort: 8080
+          name: http
+          protocol: TCP
+        readinessProbe:
+          failureThreshold: 3
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 3
+          periodSeconds: 3
+          timeoutSeconds: 10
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
+          runAsUser: 65534
+      nodeSelector: null
+      priorityClassName: null
       serviceAccountName: my-okteto
+      automountServiceAccountToken: false
       tolerations: null
-      nodeSelector: null
       volumes:
       - name: tls-certs
@@ -64,45 +116,2 @@
           defaultMode: 420
           secretName: default-ssl-certificate-selfsigned
-      priorityClassName: null
-      containers:
-      - name: default-backend
-        image: okteto/backend:143246320
-        imagePullPolicy: IfNotPresent
-        ports:
-        - name: http
-          containerPort: 8080
-          protocol: TCP
-        env: null
-        envFrom:
-        - configMapRef:
-            name: my-okteto
-        - secretRef:
-            name: my-okteto
-        - secretRef:
-            name: okteto-cloud-secret
-            optional: true
-        readinessProbe:
-          httpGet:
-            path: /healthz
-            port: 8080
-          initialDelaySeconds: 3
-          periodSeconds: 3
-          failureThreshold: 3
-          timeoutSeconds: 10
-        livenessProbe:
-          httpGet:
-            path: /healthz
-            port: 8080
-          initialDelaySeconds: 3
-          periodSeconds: 3
-          failureThreshold: 3
-          timeoutSeconds: 10
-        resources: {}
-        securityContext:
-          allowPrivilegeEscalation: false
-          capabilities:
-            drop:
-            - ALL
-          readOnlyRootFilesystem: true
-          runAsNonRoot: true
-          runAsUser: 65534
```

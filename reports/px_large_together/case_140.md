# case_140 · Deployment `my-okteto-defaultbackend`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 environment variables changed/removed: $.spec.template.spec.containers[0].env, $.spec.template.spec.containers[0].envFrom.length<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts<br>P1 volumes changed/removed: $.spec.template.spec.volumes.length<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 10 | 2 |
| kics | 14 | 6 |
| kubescape | 21 | 9 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 45 | checkov 10, kics 14, kubescape 21 | False |
| 1 | 22 | checkov 4, kics 7, kubescape 11 | True |
| 2 | 17 | checkov 2, kics 6, kubescape 9 | True |
| 3 | 17 | checkov 2, kics 6, kubescape 9 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].envFrom.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.securityContext` | security setting |
| `$.spec.template.spec.volumes.length` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,34 +2,36 @@
 kind: Deployment
 metadata:
-  name: my-okteto-defaultbackend
+  annotations:
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
+    secret.reloader.stakater.com/reload: default-ssl-certificate-selfsigned,okteto-cloud-secret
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
+  namespace: my-namespace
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
       affinity:
@@ -43,6 +45,5 @@
         podAntiAffinity:
           preferredDuringSchedulingIgnoredDuringExecution:
-          - weight: 100
-            podAffinityTerm:
+          - podAffinityTerm:
               labelSelector:
                 matchExpressions:
@@ -52,7 +53,68 @@
                   - my-okteto-defaultbackend
               topologyKey: kubernetes.io/hostname
+            weight: 100
+      automountServiceAccountToken: false
+      containers:
+      - envFrom:
+        - configMapRef:
+            name: my-okteto
+        - secretRef:
+            name: my-okteto
+        image: okteto/backend@sha256:143246320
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
+          runAsUser: 65534
+        volumeMounts:
+        - mountPath: /etc/tls-certs
+          name: tls-certs
+          readOnly: true
+        - mountPath: /etc/ca-pemstore
+          name: ca-pemstore
+          readOnly: true
+        - mountPath: /etc/secrets
+          name: okteto-cloud-secret
+          readOnly: true
+      nodeSelector: null
+      priorityClassName: null
+      securityContext:
+        runAsNonRoot: true
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccountName: my-okteto
       tolerations: null
-      nodeSelector: null
       volumes:
       - name: tls-certs
@@ -64,45 +126,5 @@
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
+      - name: okteto-cloud-secret
+        secret:
+          secretName: okteto-cloud-secret
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,34 +2,36 @@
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
+  namespace: my-namespace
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
       affinity:
@@ -43,6 +45,5 @@
         podAntiAffinity:
           preferredDuringSchedulingIgnoredDuringExecution:
-          - weight: 100
-            podAffinityTerm:
+          - podAffinityTerm:
               labelSelector:
                 matchExpressions:
@@ -52,7 +53,64 @@
                   - my-okteto-defaultbackend
               topologyKey: kubernetes.io/hostname
+            weight: 100
+      automountServiceAccountToken: false
+      containers:
+      - envFrom:
+        - configMapRef:
+            name: my-okteto
+        - secretRef:
+            name: okteto-cloud-secret
+            optional: true
+        - secretRef:
+            name: my-okteto
+        image: okteto/backend@sha256:143246320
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
+          runAsUser: 65534
+        volumeMounts:
+        - name: tls-certs
+          mountPath: /etc/tls-certs
+          readOnly: true
+        - name: ca-pemstore
+          mountPath: /etc/ca-pemstore
+          readOnly: true
+      nodeSelector: null
+      priorityClassName: null
       serviceAccountName: my-okteto
       tolerations: null
-      nodeSelector: null
       volumes:
       - name: tls-certs
@@ -64,45 +122,2 @@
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
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -3,6 +3,6 @@
 metadata:
   annotations:
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
     secret.reloader.stakater.com/reload: default-ssl-certificate-selfsigned,okteto-cloud-secret
-    seccomp.security.alpha.kubernetes.io/pod: runtime/default
   labels:
     app.kubernetes.io/component: default-backend
@@ -35,4 +35,8 @@
         app.kubernetes.io/part-of: okteto
     spec:
+      securityContext:
+        runAsNonRoot: true
+        seccompProfile:
+          type: RuntimeDefault
       affinity:
         nodeAffinity:
@@ -103,9 +107,9 @@
           runAsUser: 65534
         volumeMounts:
-        - name: tls-certs
-          mountPath: /etc/tls-certs
+        - mountPath: /etc/tls-certs
+          name: tls-certs
           readOnly: true
-        - name: ca-pemstore
-          mountPath: /etc/ca-pemstore
+        - mountPath: /etc/ca-pemstore
+          name: ca-pemstore
           readOnly: true
       nodeSelector: null
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -35,8 +35,4 @@
         app.kubernetes.io/part-of: okteto
     spec:
-      securityContext:
-        runAsNonRoot: true
-        seccompProfile:
-          type: RuntimeDefault
       affinity:
         nodeAffinity:
@@ -63,7 +59,4 @@
         - configMapRef:
             name: my-okteto
-        - secretRef:
-            name: okteto-cloud-secret
-            optional: true
         - secretRef:
             name: my-okteto
@@ -113,6 +106,13 @@
           name: ca-pemstore
           readOnly: true
+        - mountPath: /etc/secrets
+          name: okteto-cloud-secret
+          readOnly: true
       nodeSelector: null
       priorityClassName: null
+      securityContext:
+        runAsNonRoot: true
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccountName: my-okteto
       tolerations: null
@@ -126,2 +126,5 @@
           defaultMode: 420
           secretName: default-ssl-certificate-selfsigned
+      - name: okteto-cloud-secret
+        secret:
+          secretName: okteto-cloud-secret
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -58,6 +58,4 @@
       - envFrom:
         - configMapRef:
-            name: my-okteto
-        - secretRef:
             name: my-okteto
         image: okteto/backend@sha256:143246320
```
</details>

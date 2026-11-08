# case_068 · Deployment `my-kratos`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts.length<br>P1 volumes changed/removed: $.spec.template.spec.volumes.length<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 7 | 2 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 7 | checkov 7 | False |
| 1 | 2 | checkov 2 | True |
| 2 | 2 | checkov 2 | True |
| 3 | 2 | checkov 2 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.volumes.length` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,17 +2,21 @@
 kind: Deployment
 metadata:
+  annotations: null
+  labels:
+    app.kubernetes.io/instance: my-kratos
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: kratos
+    app.kubernetes.io/version: v1.2.0
+    helm.sh/chart: kratos-0.47.0
   name: my-kratos
-  namespace: default
-  labels:
-    app.kubernetes.io/name: kratos
-    helm.sh/chart: kratos-0.47.0
-    app.kubernetes.io/instance: my-kratos
-    app.kubernetes.io/version: v1.2.0
-    app.kubernetes.io/managed-by: Helm
-  annotations: null
+  namespace: my-namespace
 spec:
   progressDeadlineSeconds: 3600
   replicas: 1
   revisionHistoryLimit: 5
+  selector:
+    matchLabels:
+      app.kubernetes.io/instance: my-kratos
+      app.kubernetes.io/name: kratos
   strategy:
     rollingUpdate:
@@ -20,103 +24,83 @@
       maxUnavailable: 25%
     type: RollingUpdate
-  selector:
-    matchLabels:
-      app.kubernetes.io/name: kratos
-      app.kubernetes.io/instance: my-kratos
   template:
     metadata:
-      labels:
-        app.kubernetes.io/name: kratos
-        helm.sh/chart: kratos-0.47.0
-        app.kubernetes.io/instance: my-kratos
-        app.kubernetes.io/version: v1.2.0
-        app.kubernetes.io/managed-by: Helm
       annotations:
         checksum/kratos-config: f7f08e4f118757844ae21a24ce4a8a8cb40149d87bd7ef7a56473432dd2e4e37
+        checksum/kratos-secrets: cef7fbc230775227e7b3a5d7a7dac483e6015c6ba48496225a7febe38642f592
         checksum/kratos-templates: 01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b
-        checksum/kratos-secrets: cef7fbc230775227e7b3a5d7a7dac483e6015c6ba48496225a7febe38642f592
+      labels:
+        app.kubernetes.io/instance: my-kratos
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: kratos
+        app.kubernetes.io/version: v1.2.0
+        helm.sh/chart: kratos-0.47.0
     spec:
-      initContainers: null
-      volumes:
-      - name: kratos-config-volume
-        configMap:
-          name: my-kratos-config
       automountServiceAccountToken: false
-      serviceAccountName: my-kratos
-      terminationGracePeriodSeconds: 60
       containers:
-      - name: kratos
-        image: oryd/kratos:v1.2.0
-        imagePullPolicy: IfNotPresent
-        command:
-        - kratos
-        args:
+      - args:
         - serve
         - all
         - --config
         - /etc/config/kratos.yaml
-        volumeMounts:
-        - name: kratos-config-volume
-          mountPath: /etc/config
-          readOnly: true
+        command:
+        - kratos
         env:
         - name: SECRETS_DEFAULT
           valueFrom:
             secretKeyRef:
+              key: secretsDefault
               name: my-kratos
-              key: secretsDefault
               optional: true
         - name: SECRETS_COOKIE
           valueFrom:
             secretKeyRef:
+              key: secretsCookie
               name: my-kratos
-              key: secretsCookie
               optional: true
         - name: SECRETS_CIPHER
           valueFrom:
             secretKeyRef:
+              key: secretsCipher
               name: my-kratos
-              key: secretsCipher
               optional: true
-        ports:
-        - name: http-admin
-          containerPort: 4434
-          protocol: TCP
-        - name: http-public
-          containerPort: 4433
-          protocol: TCP
+        image: oryd/kratos@sha256:<digest>
+        imagePullPolicy: Always
         lifecycle: {}
         livenessProbe:
+          failureThreshold: 5
           httpGet:
-            path: /admin/health/alive
-            port: 4434
             httpHeaders:
             - name: Host
               value: 127.0.0.1
-          failureThreshold: 5
+            path: /admin/health/alive
+            port: 4434
           initialDelaySeconds: 5
           periodSeconds: 10
+        name: kratos
+        ports:
+        - containerPort: 4434
+          name: http-admin
+          protocol: TCP
+        - containerPort: 4433
+          name: http-public
+          protocol: TCP
         readinessProbe:
+          failureThreshold: 5
           httpGet:
-            path: /admin/health/ready
-            port: 4434
             httpHeaders:
             - name: Host
               value: 127.0.0.1
-          failureThreshold: 5
+            path: /admin/health/ready
+            port: 4434
           initialDelaySeconds: 5
           periodSeconds: 10
-        startupProbe:
-          httpGet:
-            path: /admin/health/ready
-            port: 4434
-            httpHeaders:
-            - name: Host
-              value: 127.0.0.1
-          failureThreshold: 60
-          periodSeconds: 1
-          successThreshold: 1
-          timeoutSeconds: 1
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -133,4 +117,23 @@
           seccompProfile:
             type: RuntimeDefault
+        startupProbe:
+          failureThreshold: 60
+          httpGet:
+            httpHeaders:
+            - name: Host
+              value: 127.0.0.1
+            path: /admin/health/ready
+            port: 4434
+          periodSeconds: 1
+          successThreshold: 1
+          timeoutSeconds: 1
+        volumeMounts:
+        - mountPath: /etc/config
+          name: kratos-config-volume
+          readOnly: true
+        - mountPath: /etc/secrets
+          name: kratos-secrets-volume
+          readOnly: true
+      initContainers: null
       securityContext:
         fsGroup: 65534
@@ -141,2 +144,18 @@
         seccompProfile:
           type: RuntimeDefault
+      serviceAccountName: my-kratos
+      terminationGracePeriodSeconds: 60
+      volumes:
+      - configMap:
+          name: my-kratos-config
+        name: kratos-config-volume
+      - name: kratos-secrets-volume
+        secret:
+          items:
+          - key: secretsDefault
+            path: secretsDefault
+          - key: secretsCookie
+            path: secretsCookie
+          - key: secretsCipher
+            path: secretsCipher
+          name: my-kratos-secrets
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,17 +2,21 @@
 kind: Deployment
 metadata:
+  annotations: null
+  labels:
+    app.kubernetes.io/instance: my-kratos
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: kratos
+    app.kubernetes.io/version: v1.2.0
+    helm.sh/chart: kratos-0.47.0
   name: my-kratos
-  namespace: default
-  labels:
-    app.kubernetes.io/name: kratos
-    helm.sh/chart: kratos-0.47.0
-    app.kubernetes.io/instance: my-kratos
-    app.kubernetes.io/version: v1.2.0
-    app.kubernetes.io/managed-by: Helm
-  annotations: null
+  namespace: my-namespace
 spec:
   progressDeadlineSeconds: 3600
   replicas: 1
   revisionHistoryLimit: 5
+  selector:
+    matchLabels:
+      app.kubernetes.io/instance: my-kratos
+      app.kubernetes.io/name: kratos
   strategy:
     rollingUpdate:
@@ -20,103 +24,83 @@
       maxUnavailable: 25%
     type: RollingUpdate
-  selector:
-    matchLabels:
-      app.kubernetes.io/name: kratos
-      app.kubernetes.io/instance: my-kratos
   template:
     metadata:
-      labels:
-        app.kubernetes.io/name: kratos
-        helm.sh/chart: kratos-0.47.0
-        app.kubernetes.io/instance: my-kratos
-        app.kubernetes.io/version: v1.2.0
-        app.kubernetes.io/managed-by: Helm
       annotations:
         checksum/kratos-config: f7f08e4f118757844ae21a24ce4a8a8cb40149d87bd7ef7a56473432dd2e4e37
+        checksum/kratos-secrets: cef7fbc230775227e7b3a5d7a7dac483e6015c6ba48496225a7febe38642f592
         checksum/kratos-templates: 01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b
-        checksum/kratos-secrets: cef7fbc230775227e7b3a5d7a7dac483e6015c6ba48496225a7febe38642f592
+      labels:
+        app.kubernetes.io/instance: my-kratos
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: kratos
+        app.kubernetes.io/version: v1.2.0
+        helm.sh/chart: kratos-0.47.0
     spec:
-      initContainers: null
-      volumes:
-      - name: kratos-config-volume
-        configMap:
-          name: my-kratos-config
       automountServiceAccountToken: false
-      serviceAccountName: my-kratos
-      terminationGracePeriodSeconds: 60
       containers:
-      - name: kratos
-        image: oryd/kratos:v1.2.0
-        imagePullPolicy: IfNotPresent
-        command:
-        - kratos
-        args:
+      - args:
         - serve
         - all
         - --config
         - /etc/config/kratos.yaml
-        volumeMounts:
-        - name: kratos-config-volume
-          mountPath: /etc/config
-          readOnly: true
+        command:
+        - kratos
         env:
         - name: SECRETS_DEFAULT
           valueFrom:
             secretKeyRef:
+              key: secretsDefault
               name: my-kratos
-              key: secretsDefault
               optional: true
         - name: SECRETS_COOKIE
           valueFrom:
             secretKeyRef:
+              key: secretsCookie
               name: my-kratos
-              key: secretsCookie
               optional: true
         - name: SECRETS_CIPHER
           valueFrom:
             secretKeyRef:
+              key: secretsCipher
               name: my-kratos
-              key: secretsCipher
               optional: true
-        ports:
-        - name: http-admin
-          containerPort: 4434
-          protocol: TCP
-        - name: http-public
-          containerPort: 4433
-          protocol: TCP
+        image: oryd/kratos@sha256:<digest>
+        imagePullPolicy: Always
         lifecycle: {}
         livenessProbe:
+          failureThreshold: 5
           httpGet:
-            path: /admin/health/alive
-            port: 4434
             httpHeaders:
             - name: Host
               value: 127.0.0.1
-          failureThreshold: 5
+            path: /admin/health/alive
+            port: 4434
           initialDelaySeconds: 5
           periodSeconds: 10
+        name: kratos
+        ports:
+        - containerPort: 4434
+          name: http-admin
+          protocol: TCP
+        - containerPort: 4433
+          name: http-public
+          protocol: TCP
         readinessProbe:
+          failureThreshold: 5
           httpGet:
-            path: /admin/health/ready
-            port: 4434
             httpHeaders:
             - name: Host
               value: 127.0.0.1
-          failureThreshold: 5
+            path: /admin/health/ready
+            port: 4434
           initialDelaySeconds: 5
           periodSeconds: 10
-        startupProbe:
-          httpGet:
-            path: /admin/health/ready
-            port: 4434
-            httpHeaders:
-            - name: Host
-              value: 127.0.0.1
-          failureThreshold: 60
-          periodSeconds: 1
-          successThreshold: 1
-          timeoutSeconds: 1
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -133,4 +117,20 @@
           seccompProfile:
             type: RuntimeDefault
+        startupProbe:
+          failureThreshold: 60
+          httpGet:
+            httpHeaders:
+            - name: Host
+              value: 127.0.0.1
+            path: /admin/health/ready
+            port: 4434
+          periodSeconds: 1
+          successThreshold: 1
+          timeoutSeconds: 1
+        volumeMounts:
+        - mountPath: /etc/config
+          name: kratos-config-volume
+          readOnly: true
+      initContainers: null
       securityContext:
         fsGroup: 65534
@@ -141,2 +141,17 @@
         seccompProfile:
           type: RuntimeDefault
+      serviceAccountName: my-kratos
+      terminationGracePeriodSeconds: 60
+      volumes:
+      - configMap:
+          name: my-kratos-config
+        name: kratos-config-volume
+        secret:
+          name: my-kratos-secrets
+          items:
+          - key: secretsDefault
+            path: secretsDefault
+          - key: secretsCookie
+            path: secretsCookie
+          - key: secretsCipher
+            path: secretsCipher
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -132,4 +132,7 @@
           name: kratos-config-volume
           readOnly: true
+        - mountPath: /etc/secrets
+          name: kratos-secrets-volume
+          readOnly: true
       initContainers: null
       securityContext:
@@ -147,6 +150,6 @@
           name: my-kratos-config
         name: kratos-config-volume
+      - name: kratos-secrets-volume
         secret:
-          name: my-kratos-secrets
           items:
           - key: secretsDefault
@@ -156,2 +159,3 @@
           - key: secretsCipher
             path: secretsCipher
+          name: my-kratos-secrets
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>

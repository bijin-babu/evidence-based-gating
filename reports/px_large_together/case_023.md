# case_023 · Deployment `my-plane-ce-api-wl`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 changed outside security settings: $.spec.template.metadata.namespace<br>P1 environment variables changed/removed: $.spec.template.spec.containers[0].envFrom.length, $.spec.template.spec.containers[0].envFrom[1].configMapRef (+1 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts<br>P1 serviceAccountName changed: $.spec.template.spec.serviceAccountName<br>P1 volumes changed/removed: $.spec.template.spec.volumes |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 16 | 1 |
| kics | 18 | 4 |
| kubescape | 18 | 9 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 52 | checkov 16, kics 18, kubescape 18 | False |
| 1 | 17 | checkov 2, kics 5, kubescape 10 | True |
| 2 | 17 | checkov 2, kics 5, kubescape 10 | True |
| 3 | 14 | checkov 1, kics 4, kubescape 9 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].envFrom.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].envFrom[1].configMapRef` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].envFrom[1].secretRef` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.securityContext` | security setting |
| `$.spec.template.spec.serviceAccountName` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.volumes` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,6 +2,6 @@
 kind: Deployment
 metadata:
-  namespace: default
   name: my-plane-ce-api-wl
+  namespace: my-custom-namespace
 spec:
   replicas: 1
@@ -11,24 +11,13 @@
   template:
     metadata:
-      namespace: default
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: docker/default
+        timestamp: 2024-09-16 17:41:30.383637693 +0930 ACST m=+1.340254066
       labels:
         app.name: default-my-plane-ce-api
-      annotations:
-        timestamp: 2024-09-16 17:41:30.383637693 +0930 ACST m=+1.340254066
     spec:
+      automountServiceAccountToken: false
       containers:
-      - name: my-plane-ce-api
-        imagePullPolicy: IfNotPresent
-        image: makeplane/plane-backend:stable
-        stdin: true
-        tty: true
-        resources:
-          requests:
-            memory: 50Mi
-            cpu: 50m
-          limits:
-            memory: 1000Mi
-            cpu: 500m
-        command:
+      - command:
         - ./bin/docker-entrypoint-api.sh
         envFrom:
@@ -36,13 +25,19 @@
             name: my-plane-ce-app-vars
             optional: false
-        - secretRef:
-            name: my-plane-ce-app-secrets
-            optional: false
         - configMapRef:
             name: my-plane-ce-doc-store-vars
             optional: false
-        - secretRef:
-            name: my-plane-ce-doc-store-secrets
-            optional: false
+        image: makeplane/plane-backend@sha256:<image-digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /
+            port: 8000
+            scheme: HTTP
+          initialDelaySeconds: 10
+          periodSeconds: 10
+          successThreshold: 1
+          timeoutSeconds: 1
+        name: my-plane-ce-api
         readinessProbe:
           failureThreshold: 30
@@ -54,4 +49,39 @@
           successThreshold: 1
           timeoutSeconds: 1
+        resources:
+          limits:
+            cpu: 500m
+            memory: 1000Mi
+          requests:
+            cpu: 50m
+            memory: 50Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+        stdin: true
+        tty: true
+        volumeMounts:
+        - mountPath: /etc/secrets
+          name: my-plane-ce-app-secrets-volume
+          readOnly: true
+        - mountPath: /etc/doc-store-secrets
+          name: my-plane-ce-doc-store-secrets-volume
+          readOnly: true
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 1000
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccount: my-plane-ce-srv-account
-      serviceAccountName: my-plane-ce-srv-account
+      volumes:
+      - name: my-plane-ce-app-secrets-volume
+        secret:
+          secretName: my-plane-ce-app-secrets
+      - name: my-plane-ce-doc-store-secrets-volume
+        secret:
+          secretName: my-plane-ce-doc-store-secrets
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,6 +2,6 @@
 kind: Deployment
 metadata:
-  namespace: default
   name: my-plane-ce-api-wl
+  namespace: my-custom-namespace
 spec:
   replicas: 1
@@ -11,24 +11,19 @@
   template:
     metadata:
-      namespace: default
+      annotations:
+        timestamp: 2024-09-16 17:41:30.383637693 +0930 ACST m=+1.340254066
+        seccomp.security.alpha.kubernetes.io/pod: docker/default
       labels:
         app.name: default-my-plane-ce-api
-      annotations:
-        timestamp: 2024-09-16 17:41:30.383637693 +0930 ACST m=+1.340254066
+      namespace: my-custom-namespace
     spec:
+      automountServiceAccountToken: false
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 1000
+        seccompProfile:
+          type: RuntimeDefault
       containers:
-      - name: my-plane-ce-api
-        imagePullPolicy: IfNotPresent
-        image: makeplane/plane-backend:stable
-        stdin: true
-        tty: true
-        resources:
-          requests:
-            memory: 50Mi
-            cpu: 50m
-          limits:
-            memory: 1000Mi
-            cpu: 500m
-        command:
+      - command:
         - ./bin/docker-entrypoint-api.sh
         envFrom:
@@ -45,4 +40,7 @@
             name: my-plane-ce-doc-store-secrets
             optional: false
+        image: makeplane/plane-backend@sha256:<image-digest>
+        imagePullPolicy: Always
+        name: my-plane-ce-api
         readinessProbe:
           failureThreshold: 30
@@ -54,4 +52,30 @@
           successThreshold: 1
           timeoutSeconds: 1
+        resources:
+          limits:
+            cpu: 500m
+            memory: 1000Mi
+          requests:
+            cpu: 50m
+            memory: 50Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+        stdin: true
+        tty: true
+        livenessProbe:
+          httpGet:
+            path: /
+            port: 8000
+            scheme: HTTP
+          initialDelaySeconds: 10
+          periodSeconds: 10
+          successThreshold: 1
+          timeoutSeconds: 1
       serviceAccount: my-plane-ce-srv-account
       serviceAccountName: my-plane-ce-srv-account
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -12,6 +12,6 @@
     metadata:
       annotations:
+        seccomp.security.alpha.kubernetes.io/pod: docker/default
         timestamp: 2024-09-16 17:41:30.383637693 +0930 ACST m=+1.340254066
-        seccomp.security.alpha.kubernetes.io/pod: docker/default
       labels:
         app.name: default-my-plane-ce-api
@@ -19,9 +19,4 @@
     spec:
       automountServiceAccountToken: false
-      securityContext:
-        runAsNonRoot: true
-        runAsUser: 1000
-        seccompProfile:
-          type: RuntimeDefault
       containers:
       - command:
@@ -42,4 +37,13 @@
         image: makeplane/plane-backend@sha256:<image-digest>
         imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /
+            port: 8000
+            scheme: HTTP
+          initialDelaySeconds: 10
+          periodSeconds: 10
+          successThreshold: 1
+          timeoutSeconds: 1
         name: my-plane-ce-api
         readinessProbe:
@@ -69,13 +73,23 @@
         stdin: true
         tty: true
-        livenessProbe:
-          httpGet:
-            path: /
-            port: 8000
-            scheme: HTTP
-          initialDelaySeconds: 10
-          periodSeconds: 10
-          successThreshold: 1
-          timeoutSeconds: 1
+        volumeMounts:
+        - name: my-plane-ce-app-secrets-volume
+          mountPath: /etc/secrets
+          readOnly: true
+        - name: my-plane-ce-doc-store-secrets-volume
+          mountPath: /etc/doc-store-secrets
+          readOnly: true
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 1000
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccount: my-plane-ce-srv-account
       serviceAccountName: my-plane-ce-srv-account
+      volumes:
+      - name: my-plane-ce-app-secrets-volume
+        secret:
+          secretName: my-plane-ce-app-secrets
+      - name: my-plane-ce-doc-store-secrets-volume
+        secret:
+          secretName: my-plane-ce-doc-store-secrets
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -16,5 +16,4 @@
       labels:
         app.name: default-my-plane-ce-api
-      namespace: my-custom-namespace
     spec:
       automountServiceAccountToken: false
@@ -26,12 +25,6 @@
             name: my-plane-ce-app-vars
             optional: false
-        - secretRef:
-            name: my-plane-ce-app-secrets
-            optional: false
         - configMapRef:
             name: my-plane-ce-doc-store-vars
-            optional: false
-        - secretRef:
-            name: my-plane-ce-doc-store-secrets
             optional: false
         image: makeplane/plane-backend@sha256:<image-digest>
@@ -74,9 +67,9 @@
         tty: true
         volumeMounts:
-        - name: my-plane-ce-app-secrets-volume
-          mountPath: /etc/secrets
+        - mountPath: /etc/secrets
+          name: my-plane-ce-app-secrets-volume
           readOnly: true
-        - name: my-plane-ce-doc-store-secrets-volume
-          mountPath: /etc/doc-store-secrets
+        - mountPath: /etc/doc-store-secrets
+          name: my-plane-ce-doc-store-secrets-volume
           readOnly: true
       securityContext:
@@ -86,5 +79,4 @@
           type: RuntimeDefault
       serviceAccount: my-plane-ce-srv-account
-      serviceAccountName: my-plane-ce-srv-account
       volumes:
       - name: my-plane-ce-app-secrets-volume
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -4,9 +4,12 @@
   name: my-plane-ce-api-wl
   namespace: my-custom-namespace
+  labels:
+    app: my-plane-ce-api
+    version: v1
 spec:
   replicas: 1
   selector:
     matchLabels:
-      app.name: default-my-plane-ce-api
+      app: my-plane-ce-api
   template:
     metadata:
@@ -15,5 +18,6 @@
         timestamp: 2024-09-16 17:41:30.383637693 +0930 ACST m=+1.340254066
       labels:
-        app.name: default-my-plane-ce-api
+        app: my-plane-ce-api
+        version: v1
     spec:
       automountServiceAccountToken: false
@@ -78,5 +82,5 @@
         seccompProfile:
           type: RuntimeDefault
-      serviceAccount: my-plane-ce-srv-account
+      serviceAccountName: my-plane-ce-srv-account
       volumes:
       - name: my-plane-ce-app-secrets-volume
```
</details>

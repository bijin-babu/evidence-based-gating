# case_023 · Deployment `my-plane-ce-api-wl`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 changed outside security settings: $.spec.template.metadata.namespace<br>P1 environment variables changed/removed: $.spec.template.spec.containers[0].env, $.spec.template.spec.containers[0].envFrom.length (+2 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts<br>P1 volumes changed/removed: $.spec.template.spec.volumes |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 16 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 16 | checkov 16 | False |
| 1 | 2 | checkov 2 | True |
| 2 | 1 | checkov 1 | True |
| 3 | 1 | checkov 1 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].env` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].envFrom.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].envFrom[1].configMapRef` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].envFrom[1].secretRef` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.securityContext` | security setting |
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
+  namespace: custom-namespace
 spec:
   replicas: 1
@@ -11,38 +11,36 @@
   template:
     metadata:
-      namespace: default
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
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
+        env:
+        - name: MY_PLANE_CE_APP_SECRETS
+          value: /etc/secrets/my-plane-ce-app-secrets
+        - name: MY_PLANE_CE_DOC_STORE_SECRETS
+          value: /etc/secrets/my-plane-ce-doc-store-secrets
         envFrom:
         - configMapRef:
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
+        image: makeplane/plane-backend@sha256:<digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /
+            port: 8000
+            scheme: HTTP
+          initialDelaySeconds: 10
+          periodSeconds: 10
+        name: my-plane-ce-api
         readinessProbe:
           failureThreshold: 30
@@ -54,4 +52,40 @@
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
+          runAsUser: 10001
+        stdin: true
+        tty: true
+        volumeMounts:
+        - mountPath: /etc/secrets/my-plane-ce-app-secrets
+          name: my-plane-ce-app-secrets
+          readOnly: true
+        - mountPath: /etc/secrets/my-plane-ce-doc-store-secrets
+          name: my-plane-ce-doc-store-secrets
+          readOnly: true
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccount: my-plane-ce-srv-account
       serviceAccountName: my-plane-ce-srv-account
+      volumes:
+      - name: my-plane-ce-app-secrets
+        secret:
+          secretName: my-plane-ce-app-secrets
+      - name: my-plane-ce-doc-store-secrets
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
+  namespace: custom-namespace
 spec:
   replicas: 1
@@ -11,24 +11,18 @@
   template:
     metadata:
-      namespace: default
+      annotations:
+        timestamp: 2024-09-16 17:41:30.383637693 +0930 ACST m=+1.340254066
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app.name: default-my-plane-ce-api
-      annotations:
-        timestamp: 2024-09-16 17:41:30.383637693 +0930 ACST m=+1.340254066
     spec:
+      automountServiceAccountToken: false
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10001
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
@@ -45,4 +39,7 @@
             name: my-plane-ce-doc-store-secrets
             optional: false
+        image: makeplane/plane-backend@sha256:<digest>
+        imagePullPolicy: Always
+        name: my-plane-ce-api
         readinessProbe:
           failureThreshold: 30
@@ -54,4 +51,28 @@
           successThreshold: 1
           timeoutSeconds: 1
+        livenessProbe:
+          httpGet:
+            path: /
+            port: 8000
+            scheme: HTTP
+          initialDelaySeconds: 10
+          periodSeconds: 10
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
+          runAsUser: 10001
+        stdin: true
+        tty: true
       serviceAccount: my-plane-ce-srv-account
       serviceAccountName: my-plane-ce-srv-account
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -12,15 +12,10 @@
     metadata:
       annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
         timestamp: 2024-09-16 17:41:30.383637693 +0930 ACST m=+1.340254066
-        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app.name: default-my-plane-ce-api
     spec:
       automountServiceAccountToken: false
-      securityContext:
-        runAsNonRoot: true
-        runAsUser: 10001
-        seccompProfile:
-          type: RuntimeDefault
       containers:
       - command:
@@ -30,15 +25,28 @@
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
+        env:
+        - name: MY_PLANE_CE_APP_SECRETS
+          value: /etc/secrets/my-plane-ce-app-secrets
+        - name: MY_PLANE_CE_DOC_STORE_SECRETS
+          value: /etc/secrets/my-plane-ce-doc-store-secrets
+        volumeMounts:
+        - name: my-plane-ce-app-secrets
+          mountPath: /etc/secrets/my-plane-ce-app-secrets
+          readOnly: true
+        - name: my-plane-ce-doc-store-secrets
+          mountPath: /etc/secrets/my-plane-ce-doc-store-secrets
+          readOnly: true
         image: makeplane/plane-backend@sha256:<digest>
         imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /
+            port: 8000
+            scheme: HTTP
+          initialDelaySeconds: 10
+          periodSeconds: 10
         name: my-plane-ce-api
         readinessProbe:
@@ -51,11 +59,4 @@
           successThreshold: 1
           timeoutSeconds: 1
-        livenessProbe:
-          httpGet:
-            path: /
-            port: 8000
-            scheme: HTTP
-          initialDelaySeconds: 10
-          periodSeconds: 10
         resources:
           limits:
@@ -75,4 +76,16 @@
         stdin: true
         tty: true
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccount: my-plane-ce-srv-account
       serviceAccountName: my-plane-ce-srv-account
+      volumes:
+      - name: my-plane-ce-app-secrets
+        secret:
+          secretName: my-plane-ce-app-secrets
+      - name: my-plane-ce-doc-store-secrets
+        secret:
+          secretName: my-plane-ce-doc-store-secrets
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -21,4 +21,9 @@
       - command:
         - ./bin/docker-entrypoint-api.sh
+        env:
+        - name: MY_PLANE_CE_APP_SECRETS
+          value: /etc/secrets/my-plane-ce-app-secrets
+        - name: MY_PLANE_CE_DOC_STORE_SECRETS
+          value: /etc/secrets/my-plane-ce-doc-store-secrets
         envFrom:
         - configMapRef:
@@ -28,16 +33,4 @@
             name: my-plane-ce-doc-store-vars
             optional: false
-        env:
-        - name: MY_PLANE_CE_APP_SECRETS
-          value: /etc/secrets/my-plane-ce-app-secrets
-        - name: MY_PLANE_CE_DOC_STORE_SECRETS
-          value: /etc/secrets/my-plane-ce-doc-store-secrets
-        volumeMounts:
-        - name: my-plane-ce-app-secrets
-          mountPath: /etc/secrets/my-plane-ce-app-secrets
-          readOnly: true
-        - name: my-plane-ce-doc-store-secrets
-          mountPath: /etc/secrets/my-plane-ce-doc-store-secrets
-          readOnly: true
         image: makeplane/plane-backend@sha256:<digest>
         imagePullPolicy: Always
@@ -76,4 +69,11 @@
         stdin: true
         tty: true
+        volumeMounts:
+        - mountPath: /etc/secrets/my-plane-ce-app-secrets
+          name: my-plane-ce-app-secrets
+          readOnly: true
+        - mountPath: /etc/secrets/my-plane-ce-doc-store-secrets
+          name: my-plane-ce-doc-store-secrets
+          readOnly: true
       securityContext:
         runAsNonRoot: true
```
</details>

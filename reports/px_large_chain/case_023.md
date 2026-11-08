# case_023 · Deployment `my-plane-ce-api-wl`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 selector changed: $.spec.selector.matchLabels.app.kubernetes.io/name, $.spec.selector.matchLabels.app.name<br>P1 labels changed: $.spec.template.metadata.labels.app.kubernetes.io/component, $.spec.template.metadata.labels.app.kubernetes.io/name (+3 more)<br>P1 changed outside security settings: $.spec.template.metadata.namespace, $.spec.template.spec.containers[0].stdin (+2 more)<br>P1 environment variables changed/removed: $.spec.template.spec.containers[0].envFrom.length, $.spec.template.spec.containers[0].envFrom[1].configMapRef (+1 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts<br>P1 volumes changed/removed: $.spec.template.spec.volumes |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 16 | 1 |
| kics | 18 | 5 |
| kubescape | 18 | 8 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 52 | checkov 16, kics 18, kubescape 18 | False |
| 1 | 16 | checkov 2, kics 5, kubescape 9 | True |
| 2 | 13 | checkov 1, kics 4, kubescape 8 | True |
| 3 | 14 | checkov 1, kics 5, kubescape 8 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.labels` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.selector.matchLabels.app.kubernetes.io/name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.selector.matchLabels.app.name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations.timestamp` | security setting |
| `$.spec.template.metadata.labels.app.kubernetes.io/component` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/part-of` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/version` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].envFrom.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].envFrom[1].configMapRef` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].envFrom[1].secretRef` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.containers[0].stdin` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].tty` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].volumeMounts` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.securityContext` | security setting |
| `$.spec.template.spec.serviceAccount` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.volumes` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,33 +2,29 @@
 kind: Deployment
 metadata:
-  namespace: default
+  labels:
+    app.kubernetes.io/component: api
+    app.kubernetes.io/name: my-plane-ce-api
+    app.kubernetes.io/part-of: my-plane-ce
+    app.kubernetes.io/version: 1.0.0
   name: my-plane-ce-api-wl
+  namespace: my-custom-namespace
 spec:
   replicas: 1
   selector:
     matchLabels:
-      app.name: default-my-plane-ce-api
+      app.kubernetes.io/name: my-plane-ce-api
   template:
     metadata:
-      namespace: default
+      annotations:
+        timestamp: '2024-09-16T17:41:30.383637693+09:30'
       labels:
-        app.name: default-my-plane-ce-api
-      annotations:
-        timestamp: 2024-09-16 17:41:30.383637693 +0930 ACST m=+1.340254066
+        app.kubernetes.io/component: api
+        app.kubernetes.io/name: my-plane-ce-api
+        app.kubernetes.io/part-of: my-plane-ce
+        app.kubernetes.io/version: 1.0.0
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
@@ -36,13 +32,19 @@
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
+          failureThreshold: 3
+          httpGet:
+            path: /
+            port: 8000
+            scheme: HTTP
+          periodSeconds: 10
+          successThreshold: 1
+          timeoutSeconds: 1
+        name: my-plane-ce-api
         readinessProbe:
           failureThreshold: 30
@@ -54,4 +56,44 @@
           successThreshold: 1
           timeoutSeconds: 1
-      serviceAccount: my-plane-ce-srv-account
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
+        stdin: false
+        tty: false
+        volumeMounts:
+        - mountPath: /etc/secrets
+          name: my-plane-ce-app-secrets
+          readOnly: true
+        - mountPath: /etc/doc-store-secrets
+          name: my-plane-ce-doc-store-secrets
+          readOnly: true
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seLinuxOptions:
+          level: s0
+        seccompProfile:
+          type: RuntimeDefault
+        sysctls:
+        - name: kernel.msgmax
+          value: '65536'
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
@@ -2,33 +2,29 @@
 kind: Deployment
 metadata:
-  namespace: default
   name: my-plane-ce-api-wl
+  namespace: my-custom-namespace
+  labels:
+    app.kubernetes.io/name: my-plane-ce-api
+    app.kubernetes.io/component: api
+    app.kubernetes.io/part-of: my-plane-ce
+    app.kubernetes.io/version: 1.0.0
 spec:
   replicas: 1
   selector:
     matchLabels:
-      app.name: default-my-plane-ce-api
+      app.kubernetes.io/name: my-plane-ce-api
   template:
     metadata:
-      namespace: default
+      annotations:
+        timestamp: '2024-09-16T17:41:30.383637693+09:30'
       labels:
-        app.name: default-my-plane-ce-api
-      annotations:
-        timestamp: 2024-09-16 17:41:30.383637693 +0930 ACST m=+1.340254066
+        app.kubernetes.io/name: my-plane-ce-api
+        app.kubernetes.io/component: api
+        app.kubernetes.io/part-of: my-plane-ce
+        app.kubernetes.io/version: 1.0.0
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
@@ -45,4 +41,16 @@
             name: my-plane-ce-doc-store-secrets
             optional: false
+        image: makeplane/plane-backend@sha256:<digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          failureThreshold: 3
+          httpGet:
+            path: /
+            port: 8000
+            scheme: HTTP
+          periodSeconds: 10
+          successThreshold: 1
+          timeoutSeconds: 1
+        name: my-plane-ce-api
         readinessProbe:
           failureThreshold: 30
@@ -54,4 +62,39 @@
           successThreshold: 1
           timeoutSeconds: 1
-      serviceAccount: my-plane-ce-srv-account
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
+          name: my-plane-ce-app-secrets
+          readOnly: true
+        - mountPath: /etc/doc-store-secrets
+          name: my-plane-ce-doc-store-secrets
+          readOnly: true
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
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

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -2,11 +2,11 @@
 kind: Deployment
 metadata:
+  labels:
+    app.kubernetes.io/component: api
+    app.kubernetes.io/name: my-plane-ce-api
+    app.kubernetes.io/part-of: my-plane-ce
+    app.kubernetes.io/version: 1.0.0
   name: my-plane-ce-api-wl
   namespace: my-custom-namespace
-  labels:
-    app.kubernetes.io/name: my-plane-ce-api
-    app.kubernetes.io/component: api
-    app.kubernetes.io/part-of: my-plane-ce
-    app.kubernetes.io/version: 1.0.0
 spec:
   replicas: 1
@@ -19,6 +19,6 @@
         timestamp: '2024-09-16T17:41:30.383637693+09:30'
       labels:
+        app.kubernetes.io/component: api
         app.kubernetes.io/name: my-plane-ce-api
-        app.kubernetes.io/component: api
         app.kubernetes.io/part-of: my-plane-ce
         app.kubernetes.io/version: 1.0.0
@@ -32,12 +32,6 @@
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
         image: makeplane/plane-backend@sha256:<digest>
@@ -89,4 +83,6 @@
         runAsNonRoot: true
         runAsUser: 10000
+        seLinuxOptions:
+          level: s0
         seccompProfile:
           type: RuntimeDefault
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -71,6 +71,6 @@
           runAsNonRoot: true
           runAsUser: 10000
-        stdin: true
-        tty: true
+        stdin: false
+        tty: false
         volumeMounts:
         - mountPath: /etc/secrets
@@ -87,4 +87,7 @@
         seccompProfile:
           type: RuntimeDefault
+        sysctls:
+        - name: kernel.msgmax
+          value: '65536'
       serviceAccountName: my-plane-ce-srv-account
       volumes:
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -87,7 +87,4 @@
         seccompProfile:
           type: RuntimeDefault
-        sysctls:
-        - name: kernel.msgmax
-          value: '65536'
       serviceAccountName: my-plane-ce-srv-account
       volumes:
```
</details>

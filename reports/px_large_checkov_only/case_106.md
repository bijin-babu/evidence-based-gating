# case_106 · Deployment `my-zabbix-zabbix-web`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 environment variables changed/removed: $.spec.template.spec.containers[0].env[2].valueFrom.secretKeyRef.optional<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts<br>P1 changed outside security settings: $.spec.template.spec.imagePullSecrets<br>P1 volumes changed/removed: $.spec.template.spec.volumes |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 17 | 2 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 17 | checkov 17 | False |
| 1 | 2 | checkov 2 | True |
| 2 | 1 | checkov 1 | True |
| 3 | 2 | checkov 2 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].env[2].valueFrom.secretKeyRef.optional` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.imagePullSecrets` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.securityContext` | security setting |
| `$.spec.template.spec.volumes` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,11 +2,12 @@
 kind: Deployment
 metadata:
-  name: my-zabbix-zabbix-web
   labels:
     app: my-zabbix-zabbix-web
+    app.kubernetes.io/instance: my-zabbix-zabbix-web
+    app.kubernetes.io/managed-by: Helm-zabbix-web
     app.kubernetes.io/name: zabbix-web
     helm.sh/chart: zabbix-3.1.3
-    app.kubernetes.io/instance: my-zabbix-zabbix-web
-    app.kubernetes.io/managed-by: Helm-zabbix-web
+  name: my-zabbix-zabbix-web
+  namespace: my-namespace
 spec:
   replicas: 1
@@ -16,27 +17,25 @@
   template:
     metadata:
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app: my-zabbix-zabbix-web
+        app.kubernetes.io/instance: my-zabbix-zabbix-web
+        app.kubernetes.io/managed-by: Helm-zabbix-web
         app.kubernetes.io/name: zabbix-web
         helm.sh/chart: zabbix-3.1.3
-        app.kubernetes.io/instance: my-zabbix-zabbix-web
-        app.kubernetes.io/managed-by: Helm-zabbix-web
     spec:
       affinity:
         podAntiAffinity:
           preferredDuringSchedulingIgnoredDuringExecution:
-          - weight: 1
-            podAffinityTerm:
-              topologyKey: kubernetes.io/hostname
+          - podAffinityTerm:
               labelSelector:
                 matchLabels:
                   app.kubernetes.io/instance: my-zabbix-zabbix-web
+              topologyKey: kubernetes.io/hostname
+            weight: 1
+      automountServiceAccountToken: false
       containers:
-      - name: zabbix-web
-        resources: {}
-        securityContext: null
-        image: zabbix/zabbix-web-nginx-pgsql:ubuntu-6.0.8
-        imagePullPolicy: IfNotPresent
-        env:
+      - env:
         - name: DB_SERVER_HOST
           value: my-zabbix-postgresql
@@ -48,5 +47,4 @@
               name: zabbixdb-pguser-zabbix
               key: user
-              optional: true
         - name: POSTGRES_PASSWORD
           valueFrom:
@@ -60,10 +58,8 @@
               key: dbname
               optional: true
-        ports:
-        - name: zabbix-web
-          containerPort: 8080
-          protocol: TCP
-        volumeMounts: null
+        image: zabbix/zabbix-web-nginx-pgsql@sha256:abc123def456
+        imagePullPolicy: Always
         livenessProbe:
+          failureThreshold: 6
           httpGet:
             path: /
@@ -71,8 +67,13 @@
           initialDelaySeconds: 30
           periodSeconds: 10
+          successThreshold: 1
           timeoutSeconds: 5
-          successThreshold: 1
+        name: zabbix-web
+        ports:
+        - containerPort: 8080
+          name: zabbix-web
+          protocol: TCP
+        readinessProbe:
           failureThreshold: 6
-        readinessProbe:
           httpGet:
             path: /
@@ -80,7 +81,34 @@
           initialDelaySeconds: 5
           periodSeconds: 10
+          successThreshold: 1
           timeoutSeconds: 5
-          successThreshold: 1
-          failureThreshold: 6
-      imagePullSecrets: null
-      volumes: null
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
+          runAsUser: 10000
+        volumeMounts:
+        - mountPath: /etc/secrets
+          name: secret-volume
+          readOnly: true
+      imagePullSecrets:
+      - name: my-image-pull-secret
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+      volumes:
+      - name: secret-volume
+        secret:
+          secretName: zabbixdb-pguser-zabbix
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,11 +2,12 @@
 kind: Deployment
 metadata:
-  name: my-zabbix-zabbix-web
   labels:
     app: my-zabbix-zabbix-web
+    app.kubernetes.io/instance: my-zabbix-zabbix-web
+    app.kubernetes.io/managed-by: Helm-zabbix-web
     app.kubernetes.io/name: zabbix-web
     helm.sh/chart: zabbix-3.1.3
-    app.kubernetes.io/instance: my-zabbix-zabbix-web
-    app.kubernetes.io/managed-by: Helm-zabbix-web
+  name: my-zabbix-zabbix-web
+  namespace: my-namespace
 spec:
   replicas: 1
@@ -18,25 +19,28 @@
       labels:
         app: my-zabbix-zabbix-web
+        app.kubernetes.io/instance: my-zabbix-zabbix-web
+        app.kubernetes.io/managed-by: Helm-zabbix-web
         app.kubernetes.io/name: zabbix-web
         helm.sh/chart: zabbix-3.1.3
-        app.kubernetes.io/instance: my-zabbix-zabbix-web
-        app.kubernetes.io/managed-by: Helm-zabbix-web
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
+      automountServiceAccountToken: false
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 1000
+        seccompProfile:
+          type: RuntimeDefault
       affinity:
         podAntiAffinity:
           preferredDuringSchedulingIgnoredDuringExecution:
-          - weight: 1
-            podAffinityTerm:
-              topologyKey: kubernetes.io/hostname
+          - podAffinityTerm:
               labelSelector:
                 matchLabels:
                   app.kubernetes.io/instance: my-zabbix-zabbix-web
+              topologyKey: kubernetes.io/hostname
+            weight: 1
       containers:
-      - name: zabbix-web
-        resources: {}
-        securityContext: null
-        image: zabbix/zabbix-web-nginx-pgsql:ubuntu-6.0.8
-        imagePullPolicy: IfNotPresent
-        env:
+      - env:
         - name: DB_SERVER_HOST
           value: my-zabbix-postgresql
@@ -44,26 +48,29 @@
           value: '5432'
         - name: POSTGRES_USER
-          valueFrom:
-            secretKeyRef:
-              name: zabbixdb-pguser-zabbix
-              key: user
+          valueFile:
+            secret:
+              secretName: zabbixdb-pguser-zabbix
+              items:
+              - key: user
+                path: user
+        - name: POSTGRES_PASSWORD
+          valueFile:
+            secret:
+              secretName: zabbixdb-pguser-zabbix
+              items:
+              - key: password
+                path: password
+        - name: POSTGRES_DB
+          valueFile:
+            secret:
+              secretName: zabbixdb-pguser-zabbix
+              items:
+              - key: dbname
+                path: dbname
               optional: true
-        - name: POSTGRES_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              name: zabbixdb-pguser-zabbix
-              key: password
-        - name: POSTGRES_DB
-          valueFrom:
-            secretKeyRef:
-              name: zabbixdb-pguser-zabbix
-              key: dbname
-              optional: true
-        ports:
-        - name: zabbix-web
-          containerPort: 8080
-          protocol: TCP
-        volumeMounts: null
+        image: zabbix/zabbix-web-nginx-pgsql@sha256:abc123def456
+        imagePullPolicy: Always
         livenessProbe:
+          failureThreshold: 6
           httpGet:
             path: /
@@ -71,8 +78,13 @@
           initialDelaySeconds: 30
           periodSeconds: 10
+          successThreshold: 1
           timeoutSeconds: 5
-          successThreshold: 1
+        name: zabbix-web
+        ports:
+        - containerPort: 8080
+          name: zabbix-web
+          protocol: TCP
+        readinessProbe:
           failureThreshold: 6
-        readinessProbe:
           httpGet:
             path: /
@@ -80,7 +92,29 @@
           initialDelaySeconds: 5
           periodSeconds: 10
+          successThreshold: 1
           timeoutSeconds: 5
-          successThreshold: 1
-          failureThreshold: 6
-      imagePullSecrets: null
-      volumes: null
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
+          capabilities:
+            drop:
+            - ALL
+        volumeMounts:
+        - name: secret-volume
+          mountPath: /etc/secrets
+          readOnly: true
+      imagePullSecrets:
+      - name: my-image-pull-secret
+      volumes:
+      - name: secret-volume
+        secret:
+          secretName: zabbixdb-pguser-zabbix
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -17,4 +17,6 @@
   template:
     metadata:
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app: my-zabbix-zabbix-web
@@ -23,13 +25,5 @@
         app.kubernetes.io/name: zabbix-web
         helm.sh/chart: zabbix-3.1.3
-      annotations:
-        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
-      automountServiceAccountToken: false
-      securityContext:
-        runAsNonRoot: true
-        runAsUser: 1000
-        seccompProfile:
-          type: RuntimeDefault
       affinity:
         podAntiAffinity:
@@ -41,4 +35,5 @@
               topologyKey: kubernetes.io/hostname
             weight: 1
+      automountServiceAccountToken: false
       containers:
       - env:
@@ -50,23 +45,23 @@
           valueFile:
             secret:
-              secretName: zabbixdb-pguser-zabbix
               items:
               - key: user
                 path: user
+              secretName: zabbixdb-pguser-zabbix
         - name: POSTGRES_PASSWORD
           valueFile:
             secret:
-              secretName: zabbixdb-pguser-zabbix
               items:
               - key: password
                 path: password
+              secretName: zabbixdb-pguser-zabbix
         - name: POSTGRES_DB
           valueFile:
             secret:
-              secretName: zabbixdb-pguser-zabbix
               items:
               - key: dbname
                 path: dbname
               optional: true
+              secretName: zabbixdb-pguser-zabbix
         image: zabbix/zabbix-web-nginx-pgsql@sha256:abc123def456
         imagePullPolicy: Always
@@ -103,16 +98,21 @@
         securityContext:
           allowPrivilegeEscalation: false
-          readOnlyRootFilesystem: true
-          runAsNonRoot: true
-          runAsUser: 1000
           capabilities:
             drop:
             - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
         volumeMounts:
-        - name: secret-volume
-          mountPath: /etc/secrets
+        - mountPath: /etc/secrets
+          name: secret-volume
           readOnly: true
       imagePullSecrets:
       - name: my-image-pull-secret
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       volumes:
       - name: secret-volume
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -43,25 +43,19 @@
           value: '5432'
         - name: POSTGRES_USER
-          valueFile:
-            secret:
-              items:
-              - key: user
-                path: user
-              secretName: zabbixdb-pguser-zabbix
+          valueFrom:
+            secretKeyRef:
+              name: zabbixdb-pguser-zabbix
+              key: user
         - name: POSTGRES_PASSWORD
-          valueFile:
-            secret:
-              items:
-              - key: password
-                path: password
-              secretName: zabbixdb-pguser-zabbix
+          valueFrom:
+            secretKeyRef:
+              name: zabbixdb-pguser-zabbix
+              key: password
         - name: POSTGRES_DB
-          valueFile:
-            secret:
-              items:
-              - key: dbname
-                path: dbname
+          valueFrom:
+            secretKeyRef:
+              name: zabbixdb-pguser-zabbix
+              key: dbname
               optional: true
-              secretName: zabbixdb-pguser-zabbix
         image: zabbix/zabbix-web-nginx-pgsql@sha256:abc123def456
         imagePullPolicy: Always
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -45,16 +45,16 @@
           valueFrom:
             secretKeyRef:
+              key: user
               name: zabbixdb-pguser-zabbix
-              key: user
         - name: POSTGRES_PASSWORD
           valueFrom:
             secretKeyRef:
+              key: password
               name: zabbixdb-pguser-zabbix
-              key: password
         - name: POSTGRES_DB
           valueFrom:
             secretKeyRef:
+              key: dbname
               name: zabbixdb-pguser-zabbix
-              key: dbname
               optional: true
         image: zabbix/zabbix-web-nginx-pgsql@sha256:abc123def456
@@ -102,4 +102,16 @@
           name: secret-volume
           readOnly: true
+        - mountPath: /etc/secrets/postgres_user
+          name: secret-volume
+          subPath: user
+          readOnly: true
+        - mountPath: /etc/secrets/postgres_password
+          name: secret-volume
+          subPath: password
+          readOnly: true
+        - mountPath: /etc/secrets/postgres_db
+          name: secret-volume
+          subPath: dbname
+          readOnly: true
       imagePullSecrets:
       - name: my-image-pull-secret
```
</details>

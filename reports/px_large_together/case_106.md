# case_106 · Deployment `my-zabbix-zabbix-web`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 environment variables changed/removed: $.spec.template.spec.containers[0].env[2].name, $.spec.template.spec.containers[0].env[2].value (+8 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts<br>P1 changed outside security settings: $.spec.template.spec.imagePullSecrets<br>P1 volumes changed/removed: $.spec.template.spec.volumes |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 17 | 2 |
| kics | 19 | 6 |
| kubescape | 21 | 7 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 57 | checkov 17, kics 19, kubescape 21 | False |
| 1 | 16 | checkov 3, kics 6, kubescape 7 | True |
| 2 | 14 | checkov 2, kics 5, kubescape 7 | True |
| 3 | 15 | checkov 2, kics 6, kubescape 7 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].env[2].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[2].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[2].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[3].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[3].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[3].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[4].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[4].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[4].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].envFrom` | ⚠️ **not a security setting – blocks gate v2** |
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
+  namespace: zabbix
 spec:
   replicas: 1
@@ -18,52 +19,38 @@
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
         - name: DB_SERVER_PORT
           value: '5432'
+        - name: POSTGRES_DB
+          value: /etc/zabbix/secrets/dbname
         - name: POSTGRES_USER
-          valueFrom:
-            secretKeyRef:
-              name: zabbixdb-pguser-zabbix
-              key: user
-              optional: true
+          value: /etc/zabbix/secrets/user
         - name: POSTGRES_PASSWORD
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
+          value: /etc/zabbix/secrets/password
+        envFrom:
+        - secretRef:
+            name: zabbixdb-pguser-zabbix
+        image: zabbix/zabbix-web-nginx-pgsql@sha256:abcdef1234567890
+        imagePullPolicy: Always
         livenessProbe:
+          failureThreshold: 6
           httpGet:
             path: /
@@ -71,8 +58,13 @@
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
@@ -80,7 +72,35 @@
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
+        - mountPath: /etc/zabbix/secrets
+          name: zabbix-secrets
+          readOnly: true
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+        sysctls:
+        - name: kernel.msgmax
+          value: '65536'
+      volumes:
+      - name: zabbix-secrets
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
+  namespace: zabbix
 spec:
   replicas: 1
@@ -18,25 +19,26 @@
       labels:
         app: my-zabbix-zabbix-web
+        app.kubernetes.io/instance: my-zabbix-zabbix-web
+        app.kubernetes.io/managed-by: Helm-zabbix-web
         app.kubernetes.io/name: zabbix-web
         helm.sh/chart: zabbix-3.1.3
-        app.kubernetes.io/instance: my-zabbix-zabbix-web
-        app.kubernetes.io/managed-by: Helm-zabbix-web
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
@@ -46,24 +48,22 @@
           valueFrom:
             secretKeyRef:
+              key: user
               name: zabbixdb-pguser-zabbix
-              key: user
               optional: true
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
-        ports:
-        - name: zabbix-web
-          containerPort: 8080
-          protocol: TCP
-        volumeMounts: null
+        image: zabbix/zabbix-web-nginx-pgsql@sha256:abcdef1234567890
+        imagePullPolicy: Always
         livenessProbe:
+          failureThreshold: 6
           httpGet:
             path: /
@@ -71,8 +71,13 @@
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
@@ -80,7 +85,27 @@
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
+        - name: zabbix-secrets
+          mountPath: /etc/zabbix/secrets
+          readOnly: true
+      volumes:
+      - name: zabbix-secrets
+        secret:
+          secretName: zabbixdb-pguser-zabbix
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -24,10 +24,4 @@
         helm.sh/chart: zabbix-3.1.3
     spec:
-      automountServiceAccountToken: false
-      securityContext:
-        runAsNonRoot: true
-        runAsUser: 1000
-        seccompProfile:
-          type: RuntimeDefault
       affinity:
         podAntiAffinity:
@@ -39,4 +33,5 @@
               topologyKey: kubernetes.io/hostname
             weight: 1
+      automountServiceAccountToken: false
       containers:
       - env:
@@ -45,4 +40,10 @@
         - name: DB_SERVER_PORT
           value: '5432'
+        - name: POSTGRES_DB
+          valueFrom:
+            secretKeyRef:
+              key: dbname
+              name: zabbixdb-pguser-zabbix
+              optional: true
         - name: POSTGRES_USER
           valueFrom:
@@ -56,10 +57,7 @@
               key: password
               name: zabbixdb-pguser-zabbix
-        - name: POSTGRES_DB
-          valueFrom:
-            secretKeyRef:
-              key: dbname
-              name: zabbixdb-pguser-zabbix
-              optional: true
+        envFrom:
+        - secretRef:
+            name: zabbixdb-pguser-zabbix
         image: zabbix/zabbix-web-nginx-pgsql@sha256:abcdef1234567890
         imagePullPolicy: Always
@@ -96,14 +94,19 @@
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
-        - name: zabbix-secrets
-          mountPath: /etc/zabbix/secrets
+        - mountPath: /etc/zabbix/secrets
+          name: zabbix-secrets
           readOnly: true
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       volumes:
       - name: zabbix-secrets
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -41,20 +41,9 @@
           value: '5432'
         - name: POSTGRES_DB
-          valueFrom:
-            secretKeyRef:
-              key: dbname
-              name: zabbixdb-pguser-zabbix
-              optional: true
+          value: /etc/zabbix/secrets/dbname
         - name: POSTGRES_USER
-          valueFrom:
-            secretKeyRef:
-              key: user
-              name: zabbixdb-pguser-zabbix
-              optional: true
+          value: /etc/zabbix/secrets/user
         - name: POSTGRES_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              key: password
-              name: zabbixdb-pguser-zabbix
+          value: /etc/zabbix/secrets/password
         envFrom:
         - secretRef:
@@ -109,4 +98,7 @@
         seccompProfile:
           type: RuntimeDefault
+        sysctls:
+        - name: kernel.msgmax
+          value: '65536'
       volumes:
       - name: zabbix-secrets
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -41,12 +41,9 @@
           value: '5432'
         - name: POSTGRES_DB
-          value: /etc/zabbix/secrets/dbname
+          valueFile: /etc/zabbix/secrets/dbname
         - name: POSTGRES_USER
-          value: /etc/zabbix/secrets/user
+          valueFile: /etc/zabbix/secrets/user
         - name: POSTGRES_PASSWORD
-          value: /etc/zabbix/secrets/password
-        envFrom:
-        - secretRef:
-            name: zabbixdb-pguser-zabbix
+          valueFile: /etc/zabbix/secrets/password
         image: zabbix/zabbix-web-nginx-pgsql@sha256:abcdef1234567890
         imagePullPolicy: Always
```
</details>

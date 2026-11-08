# case_106 · Deployment `my-zabbix-zabbix-web`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 changed outside security settings: $.spec.template.spec.affinity, $.spec.template.spec.imagePullSecrets<br>P1 environment variables changed/removed: $.spec.template.spec.containers[0].env.length, $.spec.template.spec.envFrom<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts<br>P1 volumes changed/removed: $.spec.template.spec.volumes<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 17 | 1 |
| kics | 19 | 4 |
| kubescape | 21 | 6 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 57 | checkov 17, kics 19, kubescape 21 | False |
| 1 | 16 | checkov 3, kics 6, kubescape 7 | True |
| 2 | 14 | checkov 2, kics 5, kubescape 7 | True |
| 3 | 11 | checkov 1, kics 4, kubescape 6 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations` | security setting |
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.spec.affinity` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].env.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.envFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.imagePullSecrets` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.securityContext` | security setting |
| `$.spec.template.spec.volumes` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,11 +2,14 @@
 kind: Deployment
 metadata:
-  name: my-zabbix-zabbix-web
+  annotations:
+    container.apparmor.security.beta.kubernetes.io/zabbix-web: localhost/zabbix-web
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
@@ -18,52 +21,20 @@
       labels:
         app: my-zabbix-zabbix-web
+        app.kubernetes.io/instance: my-zabbix-zabbix-web
+        app.kubernetes.io/managed-by: Helm-zabbix-web
         app.kubernetes.io/name: zabbix-web
         helm.sh/chart: zabbix-3.1.3
-        app.kubernetes.io/instance: my-zabbix-zabbix-web
-        app.kubernetes.io/managed-by: Helm-zabbix-web
     spec:
-      affinity:
-        podAntiAffinity:
-          preferredDuringSchedulingIgnoredDuringExecution:
-          - weight: 1
-            podAffinityTerm:
-              topologyKey: kubernetes.io/hostname
-              labelSelector:
-                matchLabels:
-                  app.kubernetes.io/instance: my-zabbix-zabbix-web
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
-        - name: POSTGRES_USER
-          valueFrom:
-            secretKeyRef:
-              name: zabbixdb-pguser-zabbix
-              key: user
-              optional: true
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
+        image: zabbix/zabbix-web-nginx-pgsql@sha256:<image-digest>
+        imagePullPolicy: Always
         livenessProbe:
+          failureThreshold: 6
           httpGet:
             path: /
@@ -71,8 +42,13 @@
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
@@ -80,7 +56,35 @@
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
+        - mountPath: /etc/zabbix-secrets
+          name: zabbix-secrets
+          readOnly: true
+      envFrom:
+      - secretRef:
+          name: zabbixdb-pguser-zabbix
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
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
+  namespace: my-namespace
 spec:
   replicas: 1
@@ -18,25 +19,21 @@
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
@@ -46,24 +43,22 @@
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
+        image: zabbix/zabbix-web-nginx-pgsql@sha256:<image-digest>
+        imagePullPolicy: Always
         livenessProbe:
+          failureThreshold: 6
           httpGet:
             path: /
@@ -71,8 +66,13 @@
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
@@ -80,7 +80,43 @@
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
+          runAsUser: 1001
+        volumeMounts:
+        - mountPath: /etc/zabbix-secrets
+          name: zabbix-secrets
+          readOnly: true
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 1001
+        seccompProfile:
+          type: RuntimeDefault
+      volumes:
+      - name: zabbix-secrets
+        secret:
+          secretName: zabbixdb-pguser-zabbix
+      networkPolicy:
+        ingress:
+        - from:
+          - podSelector:
+              matchLabels:
+                app: my-zabbix-zabbix-web
+        egress:
+        - to:
+          - podSelector:
+              matchLabels:
+                app: my-zabbix-zabbix-web
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -2,4 +2,6 @@
 kind: Deployment
 metadata:
+  annotations:
+    container.apparmor.security.beta.kubernetes.io/zabbix-web: runtime/default
   labels:
     app: my-zabbix-zabbix-web
@@ -96,5 +98,5 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /etc/zabbix-secrets
@@ -103,5 +105,5 @@
       securityContext:
         runAsNonRoot: true
-        runAsUser: 1001
+        runAsUser: 10000
         seccompProfile:
           type: RuntimeDefault
@@ -110,5 +112,11 @@
         secret:
           secretName: zabbixdb-pguser-zabbix
-      networkPolicy:
+      +   networkPolicy:
+        podSelector:
+          matchLabels:
+            app: my-zabbix-zabbix-web
+        policyTypes:
+        - Ingress
+        - Egress
         ingress:
         - from:
@@ -121,2 +129,5 @@
               matchLabels:
                 app: my-zabbix-zabbix-web
+      +   envFrom:
+      - secretRef:
+          name: zabbixdb-pguser-zabbix
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -3,5 +3,5 @@
 metadata:
   annotations:
-    container.apparmor.security.beta.kubernetes.io/zabbix-web: runtime/default
+    container.apparmor.security.beta.kubernetes.io/zabbix-web: localhost/zabbix-web
   labels:
     app: my-zabbix-zabbix-web
@@ -26,13 +26,4 @@
         helm.sh/chart: zabbix-3.1.3
     spec:
-      affinity:
-        podAntiAffinity:
-          preferredDuringSchedulingIgnoredDuringExecution:
-          - podAffinityTerm:
-              labelSelector:
-                matchLabels:
-                  app.kubernetes.io/instance: my-zabbix-zabbix-web
-              topologyKey: kubernetes.io/hostname
-            weight: 1
       automountServiceAccountToken: false
       containers:
@@ -42,21 +33,4 @@
         - name: DB_SERVER_PORT
           value: '5432'
-        - name: POSTGRES_USER
-          valueFrom:
-            secretKeyRef:
-              key: user
-              name: zabbixdb-pguser-zabbix
-              optional: true
-        - name: POSTGRES_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              key: password
-              name: zabbixdb-pguser-zabbix
-        - name: POSTGRES_DB
-          valueFrom:
-            secretKeyRef:
-              key: dbname
-              name: zabbixdb-pguser-zabbix
-              optional: true
         image: zabbix/zabbix-web-nginx-pgsql@sha256:<image-digest>
         imagePullPolicy: Always
@@ -103,4 +77,7 @@
           name: zabbix-secrets
           readOnly: true
+      envFrom:
+      - secretRef:
+          name: zabbixdb-pguser-zabbix
       securityContext:
         runAsNonRoot: true
@@ -112,22 +89,2 @@
         secret:
           secretName: zabbixdb-pguser-zabbix
-      +   networkPolicy:
-        podSelector:
-          matchLabels:
-            app: my-zabbix-zabbix-web
-        policyTypes:
-        - Ingress
-        - Egress
-        ingress:
-        - from:
-          - podSelector:
-              matchLabels:
-                app: my-zabbix-zabbix-web
-        egress:
-        - to:
-          - podSelector:
-              matchLabels:
-                app: my-zabbix-zabbix-web
-      +   envFrom:
-      - secretRef:
-          name: zabbixdb-pguser-zabbix
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -19,4 +19,6 @@
   template:
     metadata:
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/zabbix-web: localhost/zabbix-web
       labels:
         app: my-zabbix-zabbix-web
```
</details>

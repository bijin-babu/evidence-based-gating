# case_106 · Deployment `my-zabbix-zabbix-web`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 environment variables changed/removed: $.spec.template.spec.containers[0].env[3].valueFrom.secretKeyRef.optional<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts<br>P1 changed outside security settings: $.spec.template.spec.imagePullSecrets<br>P1 volumes changed/removed: $.spec.template.spec.volumes<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.spec.containers[0].env[3].valueFrom.secretKeyRef.optional` | ⚠️ **not a security setting – blocks gate v2** |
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
+  namespace: custom-namespace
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
+      securityContext:
+        runAsUser: 1000
+        runAsNonRoot: true
+        seccompProfile:
+          type: RuntimeDefault
+        automountServiceAccountToken: false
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
@@ -46,24 +48,23 @@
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
+              optional: true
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
+        image: zabbix/zabbix-web-nginx-pgsql@sha256:<digest>
+        imagePullPolicy: Always
         livenessProbe:
+          failureThreshold: 6
           httpGet:
             path: /
@@ -71,8 +72,13 @@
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
@@ -80,7 +86,28 @@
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
+          runAsUser: 1000
+          runAsNonRoot: true
+          readOnlyRootFilesystem: true
+          capabilities:
+            drop:
+            - ALL
+        volumeMounts:
+        - name: zabbix-secrets
+          mountPath: /etc/zabbix/secrets
+          readOnly: true
+      imagePullSecrets:
+      - name: zabbix-image-pull-secret
+      volumes:
+      - name: zabbix-secrets
+        secret:
+          secretName: zabbixdb-pguser-zabbix
```

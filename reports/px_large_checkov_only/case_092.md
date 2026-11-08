# case_092 · Deployment `my-sentry-subscription-consumer-events`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 environment variables changed/removed: $.spec.template.spec.containers[0].env.length, $.spec.template.spec.containers[0].env[2].name (+10 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts.length, $.spec.template.spec.containers[0].volumeMounts[0].mountPath (+1 more)<br>P1 volumes changed/removed: $.spec.template.spec.volumes.length |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 18 | checkov 18 | False |
| 1 | 3 | checkov 3 | True |
| 2 | 1 | checkov 1 | True |
| 3 | 1 | checkov 1 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].env.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[2].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[2].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[2].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[3].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[3].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[3].valueFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[4].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[4].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[5].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[5].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].envFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].volumeMounts[0].mountPath` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].volumeMounts[0].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.securityContext` | security setting |
| `$.spec.template.spec.volumes.length` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,17 +2,19 @@
 kind: Deployment
 metadata:
-  name: my-sentry-subscription-consumer-events
+  annotations:
+    helm.sh/hook: post-install,post-upgrade
+    helm.sh/hook-weight: '10'
+    meta.helm.sh/release-name: my-sentry
+    meta.helm.sh/release-namespace: default
   labels:
     app: sentry
+    app.kubernetes.io/managed-by: Helm
     chart: sentry-25.7.0
+    heritage: Helm
     release: my-sentry
-    heritage: Helm
-    app.kubernetes.io/managed-by: Helm
-  annotations:
-    meta.helm.sh/release-name: my-sentry
-    meta.helm.sh/release-namespace: default
-    helm.sh/hook: post-install,post-upgrade
-    helm.sh/hook-weight: '10'
+  name: my-sentry-subscription-consumer-events
+  namespace: sentry-namespace
 spec:
+  replicas: 1
   revisionHistoryLimit: 10
   selector:
@@ -21,11 +23,10 @@
       release: my-sentry
       role: sentry-subscription-consumer-events
-  replicas: 1
   template:
     metadata:
       annotations:
+        checksum/config.yaml: 541cc84e4e68a437fb0bf675bbbe6075ec2124fe7089b62fabca4fb6920270bc
         checksum/configYml: 44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a
         checksum/sentryConfPy: d5f85a6a8afbc55eebe23801e1a51a0fb4c0428c9a73ef6708d8dc83e079cd49
-        checksum/config.yaml: 541cc84e4e68a437fb0bf675bbbe6075ec2124fe7089b62fabca4fb6920270bc
       labels:
         app: sentry
@@ -34,11 +35,7 @@
     spec:
       affinity: null
+      automountServiceAccountToken: false
       containers:
-      - name: sentry-subscription-consumer-events
-        image: getsentry/sentry:24.7.1
-        imagePullPolicy: IfNotPresent
-        command:
-        - sentry
-        args:
+      - args:
         - run
         - consumer
@@ -48,11 +45,6 @@
         - --healthcheck-file-path
         - /tmp/health.txt
-        livenessProbe:
-          exec:
-            command:
-            - rm
-            - /tmp/health.txt
-          initialDelaySeconds: 5
-          periodSeconds: 320
+        command:
+        - sentry
         env:
         - name: SNUBA
@@ -60,14 +52,4 @@
         - name: VROOM
           value: http://my-sentry-vroom:8085
-        - name: SENTRY_SECRET_KEY
-          valueFrom:
-            secretKeyRef:
-              name: my-sentry-sentry-secret
-              key: key
-        - name: POSTGRES_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              name: my-sentry-sentry-postgresql
-              key: postgres-password
         - name: POSTGRES_USER
           value: postgres
@@ -78,15 +60,61 @@
         - name: POSTGRES_PORT
           value: '5432'
+        envFrom: []
+        image: getsentry/sentry@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        livenessProbe:
+          exec:
+            command:
+            - rm
+            - /tmp/health.txt
+          initialDelaySeconds: 5
+          periodSeconds: 320
+        name: sentry-subscription-consumer-events
+        readinessProbe:
+          exec:
+            command:
+            - cat
+            - /tmp/health.txt
+          initialDelaySeconds: 5
+          periodSeconds: 320
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 200m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
         volumeMounts:
-        - mountPath: /etc/sentry
-          name: config
+        - mountPath: /etc/sentry-secret
+          name: my-sentry-sentry-secret
           readOnly: true
         - mountPath: /var/lib/sentry/files
           name: sentry-data
-        resources: {}
+        - mountPath: /etc/sentry-postgresql-secret
+          name: my-sentry-sentry-postgresql
+          readOnly: true
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
       volumes:
-      - name: config
-        configMap:
+      - configMap:
           name: my-sentry-sentry
-      - name: sentry-data
-        emptyDir: {}
+        name: config
+      - emptyDir: {}
+        name: sentry-data
+      - name: my-sentry-sentry-secret
+        secret:
+          secretName: my-sentry-sentry-secret
+      - name: my-sentry-sentry-postgresql
+        secret:
+          secretName: my-sentry-sentry-postgresql
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,17 +2,19 @@
 kind: Deployment
 metadata:
-  name: my-sentry-subscription-consumer-events
+  annotations:
+    helm.sh/hook: post-install,post-upgrade
+    helm.sh/hook-weight: '10'
+    meta.helm.sh/release-name: my-sentry
+    meta.helm.sh/release-namespace: default
   labels:
     app: sentry
+    app.kubernetes.io/managed-by: Helm
     chart: sentry-25.7.0
+    heritage: Helm
     release: my-sentry
-    heritage: Helm
-    app.kubernetes.io/managed-by: Helm
-  annotations:
-    meta.helm.sh/release-name: my-sentry
-    meta.helm.sh/release-namespace: default
-    helm.sh/hook: post-install,post-upgrade
-    helm.sh/hook-weight: '10'
+  name: my-sentry-subscription-consumer-events
+  namespace: sentry-namespace
 spec:
+  replicas: 1
   revisionHistoryLimit: 10
   selector:
@@ -21,11 +23,10 @@
       release: my-sentry
       role: sentry-subscription-consumer-events
-  replicas: 1
   template:
     metadata:
       annotations:
+        checksum/config.yaml: 541cc84e4e68a437fb0bf675bbbe6075ec2124fe7089b62fabca4fb6920270bc
         checksum/configYml: 44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a
         checksum/sentryConfPy: d5f85a6a8afbc55eebe23801e1a51a0fb4c0428c9a73ef6708d8dc83e079cd49
-        checksum/config.yaml: 541cc84e4e68a437fb0bf675bbbe6075ec2124fe7089b62fabca4fb6920270bc
       labels:
         app: sentry
@@ -34,11 +35,7 @@
     spec:
       affinity: null
+      automountServiceAccountToken: false
       containers:
-      - name: sentry-subscription-consumer-events
-        image: getsentry/sentry:24.7.1
-        imagePullPolicy: IfNotPresent
-        command:
-        - sentry
-        args:
+      - args:
         - run
         - consumer
@@ -48,11 +45,6 @@
         - --healthcheck-file-path
         - /tmp/health.txt
-        livenessProbe:
-          exec:
-            command:
-            - rm
-            - /tmp/health.txt
-          initialDelaySeconds: 5
-          periodSeconds: 320
+        command:
+        - sentry
         env:
         - name: SNUBA
@@ -60,14 +52,4 @@
         - name: VROOM
           value: http://my-sentry-vroom:8085
-        - name: SENTRY_SECRET_KEY
-          valueFrom:
-            secretKeyRef:
-              name: my-sentry-sentry-secret
-              key: key
-        - name: POSTGRES_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              name: my-sentry-sentry-postgresql
-              key: postgres-password
         - name: POSTGRES_USER
           value: postgres
@@ -78,4 +60,41 @@
         - name: POSTGRES_PORT
           value: '5432'
+        envFrom:
+        - secretRef:
+            name: my-sentry-sentry-secret
+        - secretRef:
+            name: my-sentry-sentry-postgresql
+        image: getsentry/sentry@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        livenessProbe:
+          exec:
+            command:
+            - rm
+            - /tmp/health.txt
+          initialDelaySeconds: 5
+          periodSeconds: 320
+        name: sentry-subscription-consumer-events
+        readinessProbe:
+          exec:
+            command:
+            - cat
+            - /tmp/health.txt
+          initialDelaySeconds: 5
+          periodSeconds: 320
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 200m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1001
         volumeMounts:
         - mountPath: /etc/sentry
@@ -84,9 +103,13 @@
         - mountPath: /var/lib/sentry/files
           name: sentry-data
-        resources: {}
+      securityContext:
+        runAsUser: 1001
+        runAsNonRoot: true
+        seccompProfile:
+          type: RuntimeDefault
       volumes:
-      - name: config
-        configMap:
+      - configMap:
           name: my-sentry-sentry
-      - name: sentry-data
-        emptyDir: {}
+        name: config
+      - emptyDir: {}
+        name: sentry-data
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -60,9 +60,14 @@
         - name: POSTGRES_PORT
           value: '5432'
-        envFrom:
-        - secretRef:
-            name: my-sentry-sentry-secret
-        - secretRef:
-            name: my-sentry-sentry-postgresql
+        envFrom: []
+        volumeMounts:
+        - mountPath: /etc/sentry-secret
+          name: my-sentry-sentry-secret
+          readOnly: true
+        - mountPath: /var/lib/sentry/files
+          name: sentry-data
+        - mountPath: /etc/sentry-postgresql-secret
+          name: my-sentry-sentry-postgresql
+          readOnly: true
         image: getsentry/sentry@sha256:<IMAGE_DIGEST>
         imagePullPolicy: Always
@@ -96,14 +101,8 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1001
-        volumeMounts:
-        - mountPath: /etc/sentry
-          name: config
-          readOnly: true
-        - mountPath: /var/lib/sentry/files
-          name: sentry-data
+          runAsUser: 10001
       securityContext:
-        runAsUser: 1001
         runAsNonRoot: true
+        runAsUser: 10001
         seccompProfile:
           type: RuntimeDefault
@@ -114,2 +113,8 @@
       - emptyDir: {}
         name: sentry-data
+      - name: my-sentry-sentry-secret
+        secret:
+          secretName: my-sentry-sentry-secret
+      - name: my-sentry-sentry-postgresql
+        secret:
+          secretName: my-sentry-sentry-postgresql
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -61,13 +61,4 @@
           value: '5432'
         envFrom: []
-        volumeMounts:
-        - mountPath: /etc/sentry-secret
-          name: my-sentry-sentry-secret
-          readOnly: true
-        - mountPath: /var/lib/sentry/files
-          name: sentry-data
-        - mountPath: /etc/sentry-postgresql-secret
-          name: my-sentry-sentry-postgresql
-          readOnly: true
         image: getsentry/sentry@sha256:<IMAGE_DIGEST>
         imagePullPolicy: Always
@@ -102,4 +93,13 @@
           runAsNonRoot: true
           runAsUser: 10001
+        volumeMounts:
+        - mountPath: /etc/sentry-secret
+          name: my-sentry-sentry-secret
+          readOnly: true
+        - mountPath: /var/lib/sentry/files
+          name: sentry-data
+        - mountPath: /etc/sentry-postgresql-secret
+          name: my-sentry-sentry-postgresql
+          readOnly: true
       securityContext:
         runAsNonRoot: true
```
</details>

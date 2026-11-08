# case_092 · Deployment `my-sentry-subscription-consumer-events`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 environment variables changed/removed: $.spec.template.spec.containers[0].envFrom<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts.length, $.spec.template.spec.containers[0].volumeMounts[0].mountPath (+4 more)<br>P1 volumes changed/removed: $.spec.template.spec.volumes.length |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 2 |
| kics | 21 | 5 |
| kubescape | 23 | 8 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 62 | checkov 18, kics 21, kubescape 23 | False |
| 1 | 17 | checkov 3, kics 6, kubescape 8 | True |
| 2 | 15 | checkov 2, kics 5, kubescape 8 | True |
| 3 | 15 | checkov 2, kics 5, kubescape 8 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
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
| `$.spec.template.spec.containers[0].volumeMounts[1].mountPath` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].volumeMounts[1].name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].volumeMounts[1].readOnly` | ⚠️ **not a security setting – blocks gate v2** |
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
+  namespace: my-namespace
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
@@ -63,11 +55,11 @@
           valueFrom:
             secretKeyRef:
+              key: key
               name: my-sentry-sentry-secret
-              key: key
         - name: POSTGRES_PASSWORD
           valueFrom:
             secretKeyRef:
+              key: postgres-password
               name: my-sentry-sentry-postgresql
-              key: postgres-password
         - name: POSTGRES_USER
           value: postgres
@@ -78,15 +70,64 @@
         - name: POSTGRES_PORT
           value: '5432'
+        envFrom: []
         volumeMounts:
-        - mountPath: /etc/sentry
-          name: config
+        - name: sentry-secret-volume
+          mountPath: /etc/secrets
           readOnly: true
-        - mountPath: /var/lib/sentry/files
-          name: sentry-data
-        resources: {}
+        - name: sentry-postgresql-volume
+          mountPath: /etc/secrets
+          readOnly: true
+        - name: config
+          mountPath: /etc/sentry
+          readOnly: true
+        - name: sentry-data
+          mountPath: /var/lib/sentry/files
+        image: getsentry/sentry@sha256:<image-digest>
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
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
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
+      - name: sentry-secret-volume
+        secret:
+          secretName: my-sentry-sentry-secret
+      - name: sentry-postgresql-volume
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
+  namespace: my-namespace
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
@@ -35,10 +36,5 @@
       affinity: null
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
@@ -48,11 +44,6 @@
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
@@ -63,11 +54,11 @@
           valueFrom:
             secretKeyRef:
+              key: key
               name: my-sentry-sentry-secret
-              key: key
         - name: POSTGRES_PASSWORD
           valueFrom:
             secretKeyRef:
+              key: postgres-password
               name: my-sentry-sentry-postgresql
-              key: postgres-password
         - name: POSTGRES_USER
           value: postgres
@@ -78,4 +69,36 @@
         - name: POSTGRES_PORT
           value: '5432'
+        image: getsentry/sentry@sha256:<image-digest>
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
+            cpu: 250m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
         volumeMounts:
         - mountPath: /etc/sentry
@@ -84,9 +107,14 @@
         - mountPath: /var/lib/sentry/files
           name: sentry-data
-        resources: {}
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
+      securityContext:
+        runAsUser: 1000
+        runAsNonRoot: true
+        seccompProfile:
+          type: RuntimeDefault
+      automountServiceAccountToken: false
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -35,4 +35,5 @@
     spec:
       affinity: null
+      automountServiceAccountToken: false
       containers:
       - args:
@@ -69,4 +70,9 @@
         - name: POSTGRES_PORT
           value: '5432'
+        envFrom:
+        - secretRef:
+            name: my-sentry-sentry-secret
+        - secretRef:
+            name: my-sentry-sentry-postgresql
         image: getsentry/sentry@sha256:<image-digest>
         imagePullPolicy: Always
@@ -100,5 +106,5 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /etc/sentry
@@ -107,4 +113,9 @@
         - mountPath: /var/lib/sentry/files
           name: sentry-data
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       volumes:
       - configMap:
@@ -113,8 +124,2 @@
       - emptyDir: {}
         name: sentry-data
-      securityContext:
-        runAsUser: 1000
-        runAsNonRoot: true
-        seccompProfile:
-          type: RuntimeDefault
-      automountServiceAccountToken: false
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -70,9 +70,17 @@
         - name: POSTGRES_PORT
           value: '5432'
-        envFrom:
-        - secretRef:
-            name: my-sentry-sentry-secret
-        - secretRef:
-            name: my-sentry-sentry-postgresql
+        envFrom: []
+        volumeMounts:
+        - name: sentry-secret-volume
+          mountPath: /etc/secrets
+          readOnly: true
+        - name: sentry-postgresql-volume
+          mountPath: /etc/secrets
+          readOnly: true
+        - name: config
+          mountPath: /etc/sentry
+          readOnly: true
+        - name: sentry-data
+          mountPath: /var/lib/sentry/files
         image: getsentry/sentry@sha256:<image-digest>
         imagePullPolicy: Always
@@ -107,10 +115,4 @@
           runAsNonRoot: true
           runAsUser: 10000
-        volumeMounts:
-        - mountPath: /etc/sentry
-          name: config
-          readOnly: true
-        - mountPath: /var/lib/sentry/files
-          name: sentry-data
       securityContext:
         runAsNonRoot: true
@@ -124,2 +126,8 @@
       - emptyDir: {}
         name: sentry-data
+      - name: sentry-secret-volume
+        secret:
+          secretName: my-sentry-sentry-secret
+      - name: sentry-postgresql-volume
+        secret:
+          secretName: my-sentry-sentry-postgresql
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -71,16 +71,4 @@
           value: '5432'
         envFrom: []
-        volumeMounts:
-        - name: sentry-secret-volume
-          mountPath: /etc/secrets
-          readOnly: true
-        - name: sentry-postgresql-volume
-          mountPath: /etc/secrets
-          readOnly: true
-        - name: config
-          mountPath: /etc/sentry
-          readOnly: true
-        - name: sentry-data
-          mountPath: /var/lib/sentry/files
         image: getsentry/sentry@sha256:<image-digest>
         imagePullPolicy: Always
@@ -115,4 +103,22 @@
           runAsNonRoot: true
           runAsUser: 10000
+        volumeMounts:
+        - mountPath: /etc/secrets
+          name: sentry-secret-volume
+          readOnly: true
+        - mountPath: /etc/secrets
+          name: sentry-postgresql-volume
+          readOnly: true
+        - mountPath: /etc/sentry
+          name: config
+          readOnly: true
+        - mountPath: /var/lib/sentry/files
+          name: sentry-data
+        - mountPath: /etc/secrets/sentry-secret
+          name: sentry-secret-volume
+          readOnly: true
+        - mountPath: /etc/secrets/sentry-postgresql
+          name: sentry-postgresql-volume
+          readOnly: true
       securityContext:
         runAsNonRoot: true
```
</details>

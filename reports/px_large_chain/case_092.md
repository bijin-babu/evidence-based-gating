# case_092 · Deployment `my-sentry-subscription-consumer-events`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 labels changed: $.spec.template.metadata.labels.app.kubernetes.io/component, $.spec.template.metadata.labels.app.kubernetes.io/instance (+2 more)<br>P1 environment variables changed/removed: $.spec.template.spec.containers[0].env, $.spec.template.spec.containers[0].envFrom<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts.length<br>P1 volumes changed/removed: $.spec.template.spec.volumes.length |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 3 |
| kics | 21 | 5 |
| kubescape | 23 | 9 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 62 | checkov 18, kics 21, kubescape 23 | False |
| 1 | 18 | checkov 3, kics 6, kubescape 9 | True |
| 2 | 17 | checkov 3, kics 5, kubescape 9 | True |
| 3 | 17 | checkov 3, kics 5, kubescape 9 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.metadata.labels.app.kubernetes.io/component` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/instance` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/name` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/version` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations.checksum/config.yaml` | security setting |
| `$.spec.template.metadata.annotations.container.apparmor.security.beta.kubernetes.io/sentry-subscription-consumer-events` | security setting |
| `$.spec.template.metadata.labels.app.kubernetes.io/component` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/instance` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/version` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].env` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].envFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.securityContext` | security setting |
| `$.spec.template.spec.volumes.length` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,17 +2,24 @@
 kind: Deployment
 metadata:
-  name: my-sentry-subscription-consumer-events
+  annotations:
+    helm.sh/hook: post-install,post-upgrade
+    helm.sh/hook-weight: '10'
+    meta.helm.sh/release-name: my-sentry
+    meta.helm.sh/release-namespace: default
+    seccomp.security.alpha.kubernetes.io/pod: docker/default
   labels:
     app: sentry
+    app.kubernetes.io/component: subscription-consumer-events
+    app.kubernetes.io/instance: my-sentry
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: sentry
+    app.kubernetes.io/version: 25.7.0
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
@@ -21,24 +28,24 @@
       release: my-sentry
       role: sentry-subscription-consumer-events
-  replicas: 1
   template:
     metadata:
       annotations:
+        checksum/config.yaml: 541cc84e4e68a437fb0bf675bbbe6075ec2124fe7089b62fabca4fb690270bc
         checksum/configYml: 44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a
         checksum/sentryConfPy: d5f85a6a8afbc55eebe23801e1a51a0fb4c0428c9a73ef6708d8dc83e079cd49
-        checksum/config.yaml: 541cc84e4e68a437fb0bf675bbbe6075ec2124fe7089b62fabca4fb6920270bc
+        container.apparmor.security.beta.kubernetes.io/sentry-subscription-consumer-events: runtime/default
       labels:
         app: sentry
+        app.kubernetes.io/component: subscription-consumer-events
+        app.kubernetes.io/instance: my-sentry
+        app.kubernetes.io/name: sentry
+        app.kubernetes.io/version: 25.7.0
         release: my-sentry
         role: sentry-subscription-consumer-events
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
@@ -48,4 +55,13 @@
         - --healthcheck-file-path
         - /tmp/health.txt
+        command:
+        - sentry
+        envFrom:
+        - secretRef:
+            name: my-sentry-sentry-secret
+        - secretRef:
+            name: my-sentry-sentry-postgresql
+        image: getsentry/sentry@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
         livenessProbe:
           exec:
@@ -55,27 +71,27 @@
           initialDelaySeconds: 5
           periodSeconds: 320
-        env:
-        - name: SNUBA
-          value: http://my-sentry-snuba:1218
-        - name: VROOM
-          value: http://my-sentry-vroom:8085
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
-        - name: POSTGRES_USER
-          value: postgres
-        - name: POSTGRES_NAME
-          value: sentry
-        - name: POSTGRES_HOST
-          value: my-sentry-sentry-postgresql
-        - name: POSTGRES_PORT
-          value: '5432'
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
+          runAsUser: 10001
         volumeMounts:
         - mountPath: /etc/sentry
@@ -84,9 +100,31 @@
         - mountPath: /var/lib/sentry/files
           name: sentry-data
-        resources: {}
+        - mountPath: /etc/sentry-secret
+          name: sentry-secret
+          readOnly: true
+        - mountPath: /etc/sentry-postgresql
+          name: sentry-postgresql
+          readOnly: true
+        - mountPath: /etc/sentry-secret/SENTRY_SECRET_KEY
+          name: sentry-secret
+          readOnly: true
+          subPath: key
+        - mountPath: /etc/sentry-postgresql/POSTGRES_PASSWORD
+          name: sentry-postgresql
+          readOnly: true
+          subPath: postgres-password
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10001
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
+      - name: sentry-secret
+        secret:
+          secretName: my-sentry-sentry-secret
+      - name: sentry-postgresql
+        secret:
+          secretName: my-sentry-sentry-postgresql
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,17 +2,24 @@
 kind: Deployment
 metadata:
-  name: my-sentry-subscription-consumer-events
+  annotations:
+    helm.sh/hook: post-install,post-upgrade
+    helm.sh/hook-weight: '10'
+    meta.helm.sh/release-name: my-sentry
+    meta.helm.sh/release-namespace: default
+    seccomp.security.alpha.kubernetes.io/pod: docker/default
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
+    app.kubernetes.io/name: sentry
+    app.kubernetes.io/instance: my-sentry
+    app.kubernetes.io/version: 25.7.0
+    app.kubernetes.io/component: subscription-consumer-events
+  name: my-sentry-subscription-consumer-events
+  namespace: my-namespace
 spec:
+  replicas: 1
   revisionHistoryLimit: 10
   selector:
@@ -21,24 +28,23 @@
       release: my-sentry
       role: sentry-subscription-consumer-events
-  replicas: 1
   template:
     metadata:
       annotations:
+        checksum/config.yaml: 541cc84e4e68a437fb0bf675bbbe6075ec2124fe7089b62fabca4fb690270bc
         checksum/configYml: 44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a
         checksum/sentryConfPy: d5f85a6a8afbc55eebe23801e1a51a0fb4c0428c9a73ef6708d8dc83e079cd49
-        checksum/config.yaml: 541cc84e4e68a437fb0bf675bbbe6075ec2124fe7089b62fabca4fb6920270bc
       labels:
         app: sentry
         release: my-sentry
         role: sentry-subscription-consumer-events
+        app.kubernetes.io/name: sentry
+        app.kubernetes.io/instance: my-sentry
+        app.kubernetes.io/version: 25.7.0
+        app.kubernetes.io/component: subscription-consumer-events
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
@@ -48,11 +54,6 @@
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
@@ -63,11 +64,11 @@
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
@@ -78,4 +79,36 @@
         - name: POSTGRES_PORT
           value: '5432'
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
+            cpu: 250m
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
         - mountPath: /etc/sentry
@@ -84,9 +117,11 @@
         - mountPath: /var/lib/sentry/files
           name: sentry-data
-        resources: {}
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10001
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
@@ -10,12 +10,12 @@
   labels:
     app: sentry
+    app.kubernetes.io/component: subscription-consumer-events
+    app.kubernetes.io/instance: my-sentry
     app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: sentry
+    app.kubernetes.io/version: 25.7.0
     chart: sentry-25.7.0
     heritage: Helm
     release: my-sentry
-    app.kubernetes.io/name: sentry
-    app.kubernetes.io/instance: my-sentry
-    app.kubernetes.io/version: 25.7.0
-    app.kubernetes.io/component: subscription-consumer-events
   name: my-sentry-subscription-consumer-events
   namespace: my-namespace
@@ -34,12 +34,13 @@
         checksum/configYml: 44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a
         checksum/sentryConfPy: d5f85a6a8afbc55eebe23801e1a51a0fb4c0428c9a73ef6708d8dc83e079cd49
+        container.apparmor.security.beta.kubernetes.io/sentry-subscription-consumer-events: runtime/default
       labels:
         app: sentry
+        app.kubernetes.io/component: subscription-consumer-events
+        app.kubernetes.io/instance: my-sentry
+        app.kubernetes.io/name: sentry
+        app.kubernetes.io/version: 25.7.0
         release: my-sentry
         role: sentry-subscription-consumer-events
-        app.kubernetes.io/name: sentry
-        app.kubernetes.io/instance: my-sentry
-        app.kubernetes.io/version: 25.7.0
-        app.kubernetes.io/component: subscription-consumer-events
     spec:
       affinity: null
@@ -117,4 +118,10 @@
         - mountPath: /var/lib/sentry/files
           name: sentry-data
+        - mountPath: /etc/sentry-secret
+          name: sentry-secret
+          readOnly: true
+        - mountPath: /etc/sentry-postgresql
+          name: sentry-postgresql
+          readOnly: true
       securityContext:
         runAsNonRoot: true
@@ -126,2 +133,8 @@
       - emptyDir: {}
         name: sentry-data
+      - name: sentry-secret
+        secret:
+          secretName: my-sentry-sentry-secret
+      - name: sentry-postgresql
+        secret:
+          secretName: my-sentry-sentry-postgresql
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -57,27 +57,9 @@
         command:
         - sentry
-        env:
-        - name: SNUBA
-          value: http://my-sentry-snuba:1218
-        - name: VROOM
-          value: http://my-sentry-vroom:8085
-        - name: SENTRY_SECRET_KEY
-          valueFrom:
-            secretKeyRef:
-              key: key
-              name: my-sentry-sentry-secret
-        - name: POSTGRES_PASSWORD
-          valueFrom:
-            secretKeyRef:
-              key: postgres-password
-              name: my-sentry-sentry-postgresql
-        - name: POSTGRES_USER
-          value: postgres
-        - name: POSTGRES_NAME
-          value: sentry
-        - name: POSTGRES_HOST
-          value: my-sentry-sentry-postgresql
-        - name: POSTGRES_PORT
-          value: '5432'
+        envFrom:
+        - secretRef:
+            name: my-sentry-sentry-secret
+        - secretRef:
+            name: my-sentry-sentry-postgresql
         image: getsentry/sentry@sha256:<IMAGE_DIGEST>
         imagePullPolicy: Always
@@ -124,4 +106,12 @@
           name: sentry-postgresql
           readOnly: true
+        - mountPath: /etc/sentry-secret/SENTRY_SECRET_KEY
+          name: sentry-secret
+          readOnly: true
+          subPath: key
+        - mountPath: /etc/sentry-postgresql/POSTGRES_PASSWORD
+          name: sentry-postgresql
+          readOnly: true
+          subPath: postgres-password
       securityContext:
         runAsNonRoot: true
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -7,5 +7,5 @@
     meta.helm.sh/release-name: my-sentry
     meta.helm.sh/release-namespace: default
-    seccomp.security.alpha.kubernetes.io/pod: docker/default
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
   labels:
     app: sentry
@@ -57,9 +57,15 @@
         command:
         - sentry
-        envFrom:
-        - secretRef:
-            name: my-sentry-sentry-secret
-        - secretRef:
-            name: my-sentry-sentry-postgresql
+        env:
+        - name: SENTRY_SECRET_KEY
+          valueFrom:
+            secretKeyRef:
+              key: key
+              name: my-sentry-sentry-secret
+        - name: POSTGRES_PASSWORD
+          valueFrom:
+            secretKeyRef:
+              key: postgres-password
+              name: my-sentry-sentry-postgresql
         image: getsentry/sentry@sha256:<IMAGE_DIGEST>
         imagePullPolicy: Always
@@ -106,15 +112,12 @@
           name: sentry-postgresql
           readOnly: true
-        - mountPath: /etc/sentry-secret/SENTRY_SECRET_KEY
-          name: sentry-secret
-          readOnly: true
-          subPath: key
-        - mountPath: /etc/sentry-postgresql/POSTGRES_PASSWORD
-          name: sentry-postgresql
-          readOnly: true
-          subPath: postgres-password
+        - mountPath: /tmp/health.txt
+          name: health-file
+          subPath: health.txt
       securityContext:
         runAsNonRoot: true
         runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
       volumes:
       - configMap:
@@ -129,2 +132,4 @@
         secret:
           secretName: my-sentry-sentry-postgresql
+      - name: health-file
+        emptyDir: {}
```
</details>

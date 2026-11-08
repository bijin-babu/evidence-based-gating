# case_006 · Deployment `my-sentry-snuba-generic-metrics-sets-consumer`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 environment variables changed/removed: $.spec.template.spec.containers[0].env.length, $.spec.template.spec.containers[0].envFrom<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts.length<br>P1 volumes changed/removed: $.spec.template.spec.volumes.length |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 2 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 18 | checkov 18 | False |
| 1 | 3 | checkov 3 | True |
| 2 | 2 | checkov 2 | True |
| 3 | 2 | checkov 2 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].env.length` | ⚠️ **not a security setting – blocks gate v2** |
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
@@ -2,17 +2,19 @@
 kind: Deployment
 metadata:
-  name: my-sentry-snuba-generic-metrics-sets-consumer
+  annotations:
+    helm.sh/hook: post-install,post-upgrade
+    helm.sh/hook-weight: '12'
+    meta.helm.sh/release-name: my-sentry
+    meta.helm.sh/release-namespace: default
   labels:
     app: my-sentry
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
-    helm.sh/hook-weight: '12'
+  name: my-sentry-snuba-generic-metrics-sets-consumer
+  namespace: my-namespace
 spec:
+  replicas: 1
   revisionHistoryLimit: 10
   selector:
@@ -21,10 +23,9 @@
       release: my-sentry
       role: snuba-generic-metrics-sets-consumer
-  replicas: 1
   template:
     metadata:
       annotations:
+        checksum/config.yaml: 0a1a428135a3b30d2eacbb2d6e489ffa3b0ae13774d1a6725058e62ddd35f5f4
         checksum/snubaSettingsPy: d5f85a6a8afbc55eebe23801e1a51a0fb4c0428c9a73ef6708d8dc83e079cd49
-        checksum/config.yaml: 0a1a428135a3b30d2eacbb2d6e489ffa3b0ae13774d1a6725058e62ddd35f5f4
       labels:
         app: my-sentry
@@ -33,9 +34,7 @@
     spec:
       affinity: null
+      automountServiceAccountToken: false
       containers:
-      - name: sentry-snuba
-        image: getsentry/snuba:24.7.1
-        imagePullPolicy: IfNotPresent
-        command:
+      - command:
         - snuba
         - consumer
@@ -50,4 +49,25 @@
         - --health-check-file
         - /tmp/health.txt
+        env:
+        - name: SNUBA_SETTINGS
+          value: /etc/snuba/settings.py
+        - name: DEFAULT_BROKERS
+          value: my-sentry-kafka:9092
+        - name: CLICKHOUSE_MAX_CONNECTIONS
+          value: '100'
+        - name: SENTRY_SECRET
+          valueFrom:
+            secretKeyRef:
+              name: my-sentry-snuba-env
+              key: sentrySecretKey
+        volumeMounts:
+        - mountPath: /etc/snuba
+          name: config
+          readOnly: true
+        - mountPath: /etc/secrets
+          name: secret-volume
+          readOnly: true
+        image: getsentry/snuba@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
         livenessProbe:
           exec:
@@ -57,23 +77,39 @@
           initialDelaySeconds: 5
           periodSeconds: 320
+        name: sentry-snuba
         ports:
         - containerPort: 1218
-        env:
-        - name: SNUBA_SETTINGS
-          value: /etc/snuba/settings.py
-        - name: DEFAULT_BROKERS
-          value: my-sentry-kafka:9092
-        - name: CLICKHOUSE_MAX_CONNECTIONS
-          value: '100'
-        envFrom:
-        - secretRef:
-            name: my-sentry-snuba-env
-        volumeMounts:
-        - mountPath: /etc/snuba
-          name: config
-          readOnly: true
-        resources: {}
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
           name: my-sentry-snuba
+        name: config
+      - name: secret-volume
+        secret:
+          secretName: my-sentry-snuba-env
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,17 +2,19 @@
 kind: Deployment
 metadata:
-  name: my-sentry-snuba-generic-metrics-sets-consumer
+  annotations:
+    helm.sh/hook: post-install,post-upgrade
+    helm.sh/hook-weight: '12'
+    meta.helm.sh/release-name: my-sentry
+    meta.helm.sh/release-namespace: default
   labels:
     app: my-sentry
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
-    helm.sh/hook-weight: '12'
+  name: my-sentry-snuba-generic-metrics-sets-consumer
+  namespace: my-namespace
 spec:
+  replicas: 1
   revisionHistoryLimit: 10
   selector:
@@ -21,10 +23,9 @@
       release: my-sentry
       role: snuba-generic-metrics-sets-consumer
-  replicas: 1
   template:
     metadata:
       annotations:
+        checksum/config.yaml: 0a1a428135a3b30d2eacbb2d6e489ffa3b0ae13774d1a6725058e62ddd35f5f4
         checksum/snubaSettingsPy: d5f85a6a8afbc55eebe23801e1a51a0fb4c0428c9a73ef6708d8dc83e079cd49
-        checksum/config.yaml: 0a1a428135a3b30d2eacbb2d6e489ffa3b0ae13774d1a6725058e62ddd35f5f4
       labels:
         app: my-sentry
@@ -33,9 +34,7 @@
     spec:
       affinity: null
+      automountServiceAccountToken: false
       containers:
-      - name: sentry-snuba
-        image: getsentry/snuba:24.7.1
-        imagePullPolicy: IfNotPresent
-        command:
+      - command:
         - snuba
         - consumer
@@ -50,13 +49,4 @@
         - --health-check-file
         - /tmp/health.txt
-        livenessProbe:
-          exec:
-            command:
-            - rm
-            - /tmp/health.txt
-          initialDelaySeconds: 5
-          periodSeconds: 320
-        ports:
-        - containerPort: 1218
         env:
         - name: SNUBA_SETTINGS
@@ -69,11 +59,49 @@
         - secretRef:
             name: my-sentry-snuba-env
+        image: getsentry/snuba@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        livenessProbe:
+          exec:
+            command:
+            - rm
+            - /tmp/health.txt
+          initialDelaySeconds: 5
+          periodSeconds: 320
+        name: sentry-snuba
+        ports:
+        - containerPort: 1218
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
         - mountPath: /etc/snuba
           name: config
           readOnly: true
-        resources: {}
       volumes:
-      - name: config
-        configMap:
+      - configMap:
           name: my-sentry-snuba
+        name: config
+      securityContext:
+        runAsUser: 1000
+        runAsNonRoot: true
+        seccompProfile:
+          type: RuntimeDefault
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -92,16 +92,16 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /etc/snuba
           name: config
           readOnly: true
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       volumes:
       - configMap:
           name: my-sentry-snuba
         name: config
-      securityContext:
-        runAsUser: 1000
-        runAsNonRoot: true
-        seccompProfile:
-          type: RuntimeDefault
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -56,7 +56,16 @@
         - name: CLICKHOUSE_MAX_CONNECTIONS
           value: '100'
-        envFrom:
-        - secretRef:
-            name: my-sentry-snuba-env
+        - name: SENTRY_SECRET
+          valueFrom:
+            secretKeyRef:
+              name: my-sentry-snuba-env
+              key: sentrySecretKey
+        volumeMounts:
+        - mountPath: /etc/snuba
+          name: config
+          readOnly: true
+        - mountPath: /etc/secrets
+          name: secret-volume
+          readOnly: true
         image: getsentry/snuba@sha256:<IMAGE_DIGEST>
         imagePullPolicy: Always
@@ -93,8 +102,4 @@
           runAsNonRoot: true
           runAsUser: 10000
-        volumeMounts:
-        - mountPath: /etc/snuba
-          name: config
-          readOnly: true
       securityContext:
         runAsNonRoot: true
@@ -106,2 +111,5 @@
           name: my-sentry-snuba
         name: config
+      - name: secret-volume
+        secret:
+          secretName: my-sentry-snuba-env
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -59,13 +59,6 @@
           valueFrom:
             secretKeyRef:
+              key: sentrySecretKey
               name: my-sentry-snuba-env
-              key: sentrySecretKey
-        volumeMounts:
-        - mountPath: /etc/snuba
-          name: config
-          readOnly: true
-        - mountPath: /etc/secrets
-          name: secret-volume
-          readOnly: true
         image: getsentry/snuba@sha256:<IMAGE_DIGEST>
         imagePullPolicy: Always
@@ -102,4 +95,14 @@
           runAsNonRoot: true
           runAsUser: 10000
+        volumeMounts:
+        - mountPath: /etc/snuba
+          name: config
+          readOnly: true
+        - mountPath: /etc/secrets
+          name: secret-volume
+          readOnly: true
+        - mountPath: /etc/sentry-secret
+          name: sentry-secret-volume
+          readOnly: true
       securityContext:
         runAsNonRoot: true
@@ -114,2 +117,5 @@
         secret:
           secretName: my-sentry-snuba-env
+      - name: sentry-secret-volume
+        secret:
+          secretName: my-sentry-snuba-env
```
</details>

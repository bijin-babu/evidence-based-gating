# case_096 · Deployment `my-sentry-snuba-consumer`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 changed outside security settings: $.spec.template.spec.affinity<br>P1 environment variables changed/removed: $.spec.template.spec.containers[0].env.length, $.spec.template.spec.containers[0].envFrom<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts.length<br>P1 volumes changed/removed: $.spec.template.spec.volumes.length |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 1 |
| kics | 21 | 3 |
| kubescape | 23 | 7 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 62 | checkov 18, kics 21, kubescape 23 | False |
| 1 | 17 | checkov 3, kics 6, kubescape 8 | True |
| 2 | 11 | checkov 1, kics 3, kubescape 7 | True |
| 3 | 11 | checkov 1, kics 3, kubescape 7 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.labels.app.kubernetes.io/component` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/instance` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/name` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/part-of` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/version` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations.container.apparmor.security.beta.kubernetes.io/sentry-snuba` | security setting |
| `$.spec.template.spec.affinity` | ⚠️ **not a security setting – blocks gate v2** |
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
@@ -2,17 +2,24 @@
 kind: Deployment
 metadata:
-  name: my-sentry-snuba-consumer
+  annotations:
+    helm.sh/hook: post-install,post-upgrade
+    helm.sh/hook-weight: '10'
+    meta.helm.sh/release-name: my-sentry
+    meta.helm.sh/release-namespace: default
   labels:
     app: my-sentry
+    app.kubernetes.io/component: snuba
+    app.kubernetes.io/instance: my-sentry
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: my-sentry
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
+    app.kubernetes.io/part-of: my-sentry
+  name: my-sentry-snuba-consumer
+  namespace: my-namespace
 spec:
+  replicas: 1
   revisionHistoryLimit: 10
   selector:
@@ -21,10 +28,10 @@
       release: my-sentry
       role: snuba-consumer
-  replicas: 1
   template:
     metadata:
       annotations:
+        checksum/config.yaml: 0a1a428135a3b30d2eacbb2d6e489ffa3b0ae13774d1a6725058e62ddd35f5f4
         checksum/snubaSettingsPy: d5f85a6a8afbc55eebe23801e1a51a0fb4c0428c9a73ef6708d8dc83e079cd49
-        checksum/config.yaml: 0a1a428135a3b30d2eacbb2d6e489ffa3b0ae13774d1a6725058e62ddd35f5f4
+        container.apparmor.security.beta.kubernetes.io/sentry-snuba: runtime/default
       labels:
         app: my-sentry
@@ -32,10 +39,7 @@
         role: snuba-consumer
     spec:
-      affinity: null
+      automountServiceAccountToken: false
       containers:
-      - name: sentry-snuba
-        image: getsentry/snuba:24.7.1
-        imagePullPolicy: IfNotPresent
-        command:
+      - command:
         - snuba
         - consumer
@@ -50,4 +54,15 @@
         - --health-check-file
         - /tmp/health.txt
+        env:
+        - name: SNUBA_SETTINGS
+          value: /etc/snuba/settings.py
+        - name: DEFAULT_BROKERS
+          value: my-sentry-kafka:9092
+        - name: CLICKHOUSE_MAX_CONNECTIONS
+          value: '100'
+        - name: SECRET_FILE_PATH
+          value: /etc/secrets/my-secret-file
+        image: getsentry/snuba@sha256:<image-digest>
+        imagePullPolicy: Always
         livenessProbe:
           exec:
@@ -57,23 +72,46 @@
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
         volumeMounts:
         - mountPath: /etc/snuba
           name: config
           readOnly: true
-        resources: {}
+        - mountPath: /etc/secrets
+          name: snuba-env-secret
+          readOnly: true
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
+      - name: snuba-env-secret
+        secret:
+          secretName: my-sentry-snuba-env
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,17 +2,23 @@
 kind: Deployment
 metadata:
-  name: my-sentry-snuba-consumer
+  annotations:
+    helm.sh/hook: post-install,post-upgrade
+    helm.sh/hook-weight: '10'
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
-    helm.sh/hook-weight: '10'
+    app.kubernetes.io/name: my-sentry
+    app.kubernetes.io/instance: my-sentry
+    app.kubernetes.io/version: 25.7.0
+    app.kubernetes.io/component: snuba-consumer
+  name: my-sentry-snuba-consumer
+  namespace: my-namespace
 spec:
+  replicas: 1
   revisionHistoryLimit: 10
   selector:
@@ -21,10 +27,9 @@
       release: my-sentry
       role: snuba-consumer
-  replicas: 1
   template:
     metadata:
       annotations:
+        checksum/config.yaml: 0a1a428135a3b30d2eacbb2d6e489ffa3b0ae13774d1a6725058e62ddd35f5f4
         checksum/snubaSettingsPy: d5f85a6a8afbc55eebe23801e1a51a0fb4c0428c9a73ef6708d8dc83e079cd49
-        checksum/config.yaml: 0a1a428135a3b30d2eacbb2d6e489ffa3b0ae13774d1a6725058e62ddd35f5f4
       labels:
         app: my-sentry
@@ -32,10 +37,7 @@
         role: snuba-consumer
     spec:
-      affinity: null
+      automountServiceAccountToken: false
       containers:
-      - name: sentry-snuba
-        image: getsentry/snuba:24.7.1
-        imagePullPolicy: IfNotPresent
-        command:
+      - command:
         - snuba
         - consumer
@@ -50,13 +52,4 @@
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
@@ -69,11 +62,55 @@
         - secretRef:
             name: my-sentry-snuba-env
+        image: getsentry/snuba@sha256:<image-digest>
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
+          runAsUser: 1001
         volumeMounts:
         - mountPath: /etc/snuba
           name: config
           readOnly: true
-        resources: {}
+        - mountPath: /etc/secrets
+          name: snuba-env-secret
+          readOnly: true
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 1001
+        seccompProfile:
+          type: RuntimeDefault
       volumes:
-      - name: config
-        configMap:
+      - configMap:
           name: my-sentry-snuba
+        name: config
+      - secret:
+          secretName: my-sentry-snuba-env
+        name: snuba-env-secret
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -9,12 +9,12 @@
   labels:
     app: my-sentry
+    app.kubernetes.io/component: snuba-consumer
+    app.kubernetes.io/instance: my-sentry
     app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: my-sentry
+    app.kubernetes.io/version: 25.7.0
     chart: sentry-25.7.0
     heritage: Helm
     release: my-sentry
-    app.kubernetes.io/name: my-sentry
-    app.kubernetes.io/instance: my-sentry
-    app.kubernetes.io/version: 25.7.0
-    app.kubernetes.io/component: snuba-consumer
   name: my-sentry-snuba-consumer
   namespace: my-namespace
@@ -32,4 +32,5 @@
         checksum/config.yaml: 0a1a428135a3b30d2eacbb2d6e489ffa3b0ae13774d1a6725058e62ddd35f5f4
         checksum/snubaSettingsPy: d5f85a6a8afbc55eebe23801e1a51a0fb4c0428c9a73ef6708d8dc83e079cd49
+        container.apparmor.security.beta.kubernetes.io/sentry-snuba: runtime/default
       labels:
         app: my-sentry
@@ -59,7 +60,6 @@
         - name: CLICKHOUSE_MAX_CONNECTIONS
           value: '100'
-        envFrom:
-        - secretRef:
-            name: my-sentry-snuba-env
+        - name: SECRET_FILE_PATH
+          value: /etc/secrets/my-secret-file
         image: getsentry/snuba@sha256:<image-digest>
         imagePullPolicy: Always
@@ -95,5 +95,5 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /etc/snuba
@@ -105,5 +105,5 @@
       securityContext:
         runAsNonRoot: true
-        runAsUser: 1001
+        runAsUser: 10000
         seccompProfile:
           type: RuntimeDefault
@@ -112,5 +112,5 @@
           name: my-sentry-snuba
         name: config
-      - secret:
+      - name: snuba-env-secret
+        secret:
           secretName: my-sentry-snuba-env
-        name: snuba-env-secret
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -9,5 +9,5 @@
   labels:
     app: my-sentry
-    app.kubernetes.io/component: snuba-consumer
+    app.kubernetes.io/component: snuba
     app.kubernetes.io/instance: my-sentry
     app.kubernetes.io/managed-by: Helm
@@ -17,4 +17,5 @@
     heritage: Helm
     release: my-sentry
+    app.kubernetes.io/part-of: my-sentry
   name: my-sentry-snuba-consumer
   namespace: my-namespace
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -13,9 +13,9 @@
     app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: my-sentry
+    app.kubernetes.io/part-of: my-sentry
     app.kubernetes.io/version: 25.7.0
     chart: sentry-25.7.0
     heritage: Helm
     release: my-sentry
-    app.kubernetes.io/part-of: my-sentry
   name: my-sentry-snuba-consumer
   namespace: my-namespace
```
</details>

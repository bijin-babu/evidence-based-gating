# case_006 · Deployment `my-sentry-snuba-generic-metrics-sets-consumer`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 selector changed: $.spec.selector.matchLabels.app, $.spec.selector.matchLabels.app.kubernetes.io/component (+4 more)<br>P1 labels changed: $.spec.template.metadata.labels.app, $.spec.template.metadata.labels.app.kubernetes.io/component (+4 more)<br>P1 environment variables changed/removed: $.spec.template.spec.containers[0].envFrom<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volumes changed/removed: $.spec.template.spec.volumes.length |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 1 |
| kics | 21 | 4 |
| kubescape | 23 | 6 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 62 | checkov 18, kics 21, kubescape 23 | False |
| 1 | 13 | checkov 2, kics 5, kubescape 6 | True |
| 2 | 11 | checkov 1, kics 4, kubescape 6 | True |
| 3 | 11 | checkov 1, kics 4, kubescape 6 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.labels.app` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/component` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/instance` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/name` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/part-of` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/version` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.chart` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.heritage` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.release` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.selector.matchLabels.app` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.selector.matchLabels.app.kubernetes.io/component` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.selector.matchLabels.app.kubernetes.io/instance` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.selector.matchLabels.app.kubernetes.io/name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.selector.matchLabels.release` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.selector.matchLabels.role` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/component` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/instance` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.release` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.role` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].envFrom` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |
| `$.spec.template.spec.volumes.length` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,40 +2,40 @@
 kind: Deployment
 metadata:
-  name: my-sentry-snuba-generic-metrics-sets-consumer
-  labels:
-    app: my-sentry
-    chart: sentry-25.7.0
-    release: my-sentry
-    heritage: Helm
-    app.kubernetes.io/managed-by: Helm
   annotations:
+    helm.sh/hook: post-install,post-upgrade
+    helm.sh/hook-weight: '12'
     meta.helm.sh/release-name: my-sentry
     meta.helm.sh/release-namespace: default
-    helm.sh/hook: post-install,post-upgrade
-    helm.sh/hook-weight: '12'
+  labels:
+    app.kubernetes.io/component: snuba-generic-metrics-sets-consumer
+    app.kubernetes.io/instance: my-sentry
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: my-sentry
+    app.kubernetes.io/part-of: my-sentry
+    app.kubernetes.io/version: 25.7.0
+  name: my-sentry-snuba-generic-metrics-sets-consumer
+  namespace: my-namespace
 spec:
+  replicas: 1
   revisionHistoryLimit: 10
   selector:
     matchLabels:
-      app: my-sentry
-      release: my-sentry
-      role: snuba-generic-metrics-sets-consumer
-  replicas: 1
+      app.kubernetes.io/component: snuba-generic-metrics-sets-consumer
+      app.kubernetes.io/instance: my-sentry
+      app.kubernetes.io/name: my-sentry
   template:
     metadata:
       annotations:
+        checksum/config.yaml: 0a1a428135a3b30d2eacbb2d6e489ffa3b0ae13774d1a6725058e62ddd35f5f4
         checksum/snubaSettingsPy: d5f85a6a8afbc55eebe23801e1a51a0fb4c0428c9a73ef6708d8dc83e079cd49
-        checksum/config.yaml: 0a1a428135a3b30d2eacbb2d6e489ffa3b0ae13774d1a6725058e62ddd35f5f4
       labels:
-        app: my-sentry
-        release: my-sentry
-        role: snuba-generic-metrics-sets-consumer
+        app.kubernetes.io/component: snuba-generic-metrics-sets-consumer
+        app.kubernetes.io/instance: my-sentry
+        app.kubernetes.io/name: my-sentry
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
@@ -50,4 +50,13 @@
         - --health-check-file
         - /tmp/health.txt
+        env:
+        - name: SNUBA_SETTINGS
+          value: /etc/snuba/settings.py
+        - name: DEFAULT_BROKERS
+          value: my-sentry-kafka:9092
+        - name: CLICKHOUSE_MAX_CONNECTIONS
+          value: '100'
+        image: getsentry/snuba@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
         livenessProbe:
           exec:
@@ -57,23 +66,47 @@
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
+          periodSeconds: 30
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
+          runAsUser: 10000
+          seccompProfile:
+            type: RuntimeDefault
         volumeMounts:
         - mountPath: /etc/snuba
           name: config
           readOnly: true
-        resources: {}
+      securityContext:
+        fsGroup: 1001
+        runAsGroup: 1001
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
+      - name: snuba-env
+        secret:
+          secretName: my-sentry-snuba-env
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,40 +2,40 @@
 kind: Deployment
 metadata:
-  name: my-sentry-snuba-generic-metrics-sets-consumer
-  labels:
-    app: my-sentry
-    chart: sentry-25.7.0
-    release: my-sentry
-    heritage: Helm
-    app.kubernetes.io/managed-by: Helm
   annotations:
+    helm.sh/hook: post-install,post-upgrade
+    helm.sh/hook-weight: '12'
     meta.helm.sh/release-name: my-sentry
     meta.helm.sh/release-namespace: default
-    helm.sh/hook: post-install,post-upgrade
-    helm.sh/hook-weight: '12'
+  labels:
+    app.kubernetes.io/name: my-sentry
+    app.kubernetes.io/instance: my-sentry
+    app.kubernetes.io/version: 25.7.0
+    app.kubernetes.io/component: snuba-generic-metrics-sets-consumer
+    app.kubernetes.io/part-of: my-sentry
+    app.kubernetes.io/managed-by: Helm
+  name: my-sentry-snuba-generic-metrics-sets-consumer
+  namespace: my-namespace
 spec:
+  replicas: 1
   revisionHistoryLimit: 10
   selector:
     matchLabels:
-      app: my-sentry
-      release: my-sentry
-      role: snuba-generic-metrics-sets-consumer
-  replicas: 1
+      app.kubernetes.io/name: my-sentry
+      app.kubernetes.io/instance: my-sentry
+      app.kubernetes.io/component: snuba-generic-metrics-sets-consumer
   template:
     metadata:
       annotations:
+        checksum/config.yaml: 0a1a428135a3b30d2eacbb2d6e489ffa3b0ae13774d1a6725058e62ddd35f5f4
         checksum/snubaSettingsPy: d5f85a6a8afbc55eebe23801e1a51a0fb4c0428c9a73ef6708d8dc83e079cd49
-        checksum/config.yaml: 0a1a428135a3b30d2eacbb2d6e489ffa3b0ae13774d1a6725058e62ddd35f5f4
       labels:
-        app: my-sentry
-        release: my-sentry
-        role: snuba-generic-metrics-sets-consumer
+        app.kubernetes.io/name: my-sentry
+        app.kubernetes.io/instance: my-sentry
+        app.kubernetes.io/component: snuba-generic-metrics-sets-consumer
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
@@ -50,4 +50,17 @@
         - --health-check-file
         - /tmp/health.txt
+        env:
+        - name: SNUBA_SETTINGS
+          value: /etc/snuba/settings.py
+        - name: DEFAULT_BROKERS
+          value: my-sentry-kafka:9092
+        - name: CLICKHOUSE_MAX_CONNECTIONS
+          value: '100'
+        volumeMounts:
+        - mountPath: /etc/snuba
+          name: config
+          readOnly: true
+        image: getsentry/snuba@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
         livenessProbe:
           exec:
@@ -57,23 +70,41 @@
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
+          periodSeconds: 30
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
+      securityContext:
+        seccompProfile:
+          type: RuntimeDefault
+        runAsUser: 1001
+        runAsNonRoot: true
+        runAsGroup: 1001
+        fsGroup: 1001
       volumes:
-      - name: config
-        configMap:
+      - configMap:
           name: my-sentry-snuba
+        name: config
+      - name: snuba-env
+        secret:
+          secretName: my-sentry-snuba-env
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -8,10 +8,10 @@
     meta.helm.sh/release-namespace: default
   labels:
+    app.kubernetes.io/component: snuba-generic-metrics-sets-consumer
+    app.kubernetes.io/instance: my-sentry
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: my-sentry
-    app.kubernetes.io/instance: my-sentry
+    app.kubernetes.io/part-of: my-sentry
     app.kubernetes.io/version: 25.7.0
-    app.kubernetes.io/component: snuba-generic-metrics-sets-consumer
-    app.kubernetes.io/part-of: my-sentry
-    app.kubernetes.io/managed-by: Helm
   name: my-sentry-snuba-generic-metrics-sets-consumer
   namespace: my-namespace
@@ -21,7 +21,7 @@
   selector:
     matchLabels:
+      app.kubernetes.io/component: snuba-generic-metrics-sets-consumer
+      app.kubernetes.io/instance: my-sentry
       app.kubernetes.io/name: my-sentry
-      app.kubernetes.io/instance: my-sentry
-      app.kubernetes.io/component: snuba-generic-metrics-sets-consumer
   template:
     metadata:
@@ -30,7 +30,7 @@
         checksum/snubaSettingsPy: d5f85a6a8afbc55eebe23801e1a51a0fb4c0428c9a73ef6708d8dc83e079cd49
       labels:
+        app.kubernetes.io/component: snuba-generic-metrics-sets-consumer
+        app.kubernetes.io/instance: my-sentry
         app.kubernetes.io/name: my-sentry
-        app.kubernetes.io/instance: my-sentry
-        app.kubernetes.io/component: snuba-generic-metrics-sets-consumer
     spec:
       affinity: null
@@ -57,8 +57,4 @@
         - name: CLICKHOUSE_MAX_CONNECTIONS
           value: '100'
-        volumeMounts:
-        - mountPath: /etc/snuba
-          name: config
-          readOnly: true
         image: getsentry/snuba@sha256:<IMAGE_DIGEST>
         imagePullPolicy: Always
@@ -94,12 +90,18 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10000
+          seccompProfile:
+            type: RuntimeDefault
+        volumeMounts:
+        - mountPath: /etc/snuba
+          name: config
+          readOnly: true
       securityContext:
+        fsGroup: 1001
+        runAsGroup: 1001
+        runAsNonRoot: true
+        runAsUser: 10000
         seccompProfile:
           type: RuntimeDefault
-        runAsUser: 1001
-        runAsNonRoot: true
-        runAsGroup: 1001
-        fsGroup: 1001
       volumes:
       - configMap:
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>

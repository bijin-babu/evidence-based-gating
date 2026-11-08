# case_109 · Deployment `my-sentry-snuba-subscription-consumer-events`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 changed outside security settings: $.spec.template.spec.affinity<br>P1 environment variables changed/removed: $.spec.template.spec.containers[0].envFrom.length<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts.length<br>P1 volumes changed/removed: $.spec.template.spec.volumes.length |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 1 |
| kics | 21 | 4 |
| kubescape | 23 | 7 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 62 | checkov 18, kics 21, kubescape 23 | False |
| 1 | 19 | checkov 4, kics 6, kubescape 9 | True |
| 2 | 15 | checkov 2, kics 5, kubescape 8 | True |
| 3 | 12 | checkov 1, kics 4, kubescape 7 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations.meta.helm.sh/release-namespace` | security setting |
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.spec.affinity` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].envFrom.length` | ⚠️ **not a security setting – blocks gate v2** |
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
-  name: my-sentry-snuba-subscription-consumer-events
+  annotations:
+    helm.sh/hook: post-install,post-upgrade
+    helm.sh/hook-weight: '18'
+    meta.helm.sh/release-name: my-sentry
+    meta.helm.sh/release-namespace: my-namespace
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
-    helm.sh/hook-weight: '18'
+  name: my-sentry-snuba-subscription-consumer-events
+  namespace: my-namespace
 spec:
+  replicas: 1
   revisionHistoryLimit: 10
   selector:
@@ -21,10 +23,9 @@
       release: my-sentry
       role: snuba-subscription-consumer-events
-  replicas: 1
   template:
     metadata:
       annotations:
+        checksum/config.yaml: 0a1a428135a3b30d2eacbb2d6e489ffa3b0ae13774d1a6725058e62ddd35f5f4
         checksum/snubaSettingsPy: d5f85a6a8afbc55eebe23801e1a51a0fb4c0428c9a73ef6708d8dc83e079cd49
-        checksum/config.yaml: 0a1a428135a3b30d2eacbb2d6e489ffa3b0ae13774d1a6725058e62ddd35f5f4
       labels:
         app: my-sentry
@@ -32,10 +33,7 @@
         role: snuba-subscription-consumer-events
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
         - subscriptions-scheduler-executor
@@ -49,4 +47,14 @@
         - --health-check-file
         - /tmp/health.txt
+        env:
+        - name: SNUBA_SETTINGS
+          value: /etc/snuba/settings.py
+        - name: DEFAULT_BROKERS
+          value: my-sentry-kafka:9092
+        - name: CLICKHOUSE_MAX_CONNECTIONS
+          value: '100'
+        envFrom: []
+        image: getsentry/snuba@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
         livenessProbe:
           exec:
@@ -56,23 +64,47 @@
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
+        - mountPath: /etc/snuba/settings.py
+          name: snuba-settings
+          subPath: settings.py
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
+      - name: snuba-settings
+        secret:
+          secretName: my-sentry-snuba-env
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,17 +2,18 @@
 kind: Deployment
 metadata:
-  name: my-sentry-snuba-subscription-consumer-events
+  annotations:
+    helm.sh/hook: post-install,post-upgrade
+    helm.sh/hook-weight: '18'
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
-    helm.sh/hook-weight: '18'
+  name: my-sentry-snuba-subscription-consumer-events
 spec:
+  replicas: 1
   revisionHistoryLimit: 10
   selector:
@@ -21,10 +22,9 @@
       release: my-sentry
       role: snuba-subscription-consumer-events
-  replicas: 1
   template:
     metadata:
       annotations:
+        checksum/config.yaml: 0a1a428135a3b30d2eacbb2d6e489ffa3b0ae13774d1a6725058e62ddd35f5f4
         checksum/snubaSettingsPy: d5f85a6a8afbc55eebe23801e1a51a0fb4c0428c9a73ef6708d8dc83e079cd49
-        checksum/config.yaml: 0a1a428135a3b30d2eacbb2d6e489ffa3b0ae13774d1a6725058e62ddd35f5f4
       labels:
         app: my-sentry
@@ -32,10 +32,12 @@
         role: snuba-subscription-consumer-events
     spec:
-      affinity: null
+      automountServiceAccountToken: false
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 1000
+        seccompProfile:
+          type: RuntimeDefault
       containers:
-      - name: sentry-snuba
-        image: getsentry/snuba:24.7.1
-        imagePullPolicy: IfNotPresent
-        command:
+      - command:
         - snuba
         - subscriptions-scheduler-executor
@@ -49,13 +51,4 @@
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
@@ -68,11 +61,44 @@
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
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -6,5 +6,5 @@
     helm.sh/hook-weight: '18'
     meta.helm.sh/release-name: my-sentry
-    meta.helm.sh/release-namespace: default
+    meta.helm.sh/release-namespace: my-namespace
   labels:
     app: my-sentry
@@ -14,4 +14,5 @@
     release: my-sentry
   name: my-sentry-snuba-subscription-consumer-events
+  namespace: my-namespace
 spec:
   replicas: 1
@@ -33,9 +34,4 @@
     spec:
       automountServiceAccountToken: false
-      securityContext:
-        runAsNonRoot: true
-        runAsUser: 1000
-        seccompProfile:
-          type: RuntimeDefault
       containers:
       - command:
@@ -58,4 +54,8 @@
         - name: CLICKHOUSE_MAX_CONNECTIONS
           value: '100'
+        volumeMounts:
+        - mountPath: /etc/snuba
+          name: config
+          readOnly: true
         envFrom:
         - secretRef:
@@ -94,11 +94,15 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1000
-        volumeMounts:
-        - mountPath: /etc/snuba
-          name: config
-          readOnly: true
+          runAsUser: 10000
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       volumes:
       - configMap:
           name: my-sentry-snuba
         name: config
+      - name: snuba-settings
+        secret:
+          secretName: my-sentry-snuba-env
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -54,11 +54,5 @@
         - name: CLICKHOUSE_MAX_CONNECTIONS
           value: '100'
-        volumeMounts:
-        - mountPath: /etc/snuba
-          name: config
-          readOnly: true
-        envFrom:
-        - secretRef:
-            name: my-sentry-snuba-env
+        envFrom: []
         image: getsentry/snuba@sha256:<IMAGE_DIGEST>
         imagePullPolicy: Always
@@ -95,4 +89,12 @@
           runAsNonRoot: true
           runAsUser: 10000
+        volumeMounts:
+        - mountPath: /etc/snuba
+          name: config
+          readOnly: true
+        - mountPath: /etc/snuba/settings.py
+          name: snuba-settings
+          subPath: settings.py
+          readOnly: true
       securityContext:
         runAsNonRoot: true
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -95,6 +95,6 @@
         - mountPath: /etc/snuba/settings.py
           name: snuba-settings
+          readOnly: true
           subPath: settings.py
-          readOnly: true
       securityContext:
         runAsNonRoot: true
@@ -102,4 +102,6 @@
         seccompProfile:
           type: RuntimeDefault
+        seLinuxOptions:
+          level: sandbox
       volumes:
       - configMap:
```
</details>

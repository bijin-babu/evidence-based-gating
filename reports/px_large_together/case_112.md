# case_112 · Deployment `my-sentry-snuba-group-attributes-consumer`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 environment variables changed/removed: $.spec.template.spec.containers[0].envFrom.length<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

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
| 1 | 17 | checkov 3, kics 6, kubescape 8 | True |
| 2 | 12 | checkov 1, kics 4, kubescape 7 | True |
| 3 | 12 | checkov 1, kics 4, kubescape 7 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations.apparmor.security.beta.kubernetes.io/<name>` | security setting |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].envFrom.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,17 +2,19 @@
 kind: Deployment
 metadata:
-  name: my-sentry-snuba-group-attributes-consumer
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
+  name: my-sentry-snuba-group-attributes-consumer
+  namespace: my-namespace
 spec:
+  replicas: 1
   revisionHistoryLimit: 10
   selector:
@@ -21,10 +23,11 @@
       release: my-sentry
       role: snuba-group-attributes-consumer
-  replicas: 1
   template:
     metadata:
       annotations:
+        checksum/config.yaml: 0a1a428135a3b30d2eacbb2d6e489ffa3b0ae13774d1a6725058e62ddd35f5f4
         checksum/snubaSettingsPy: d5f85a6a8afbc55eebe23801e1a51a0fb4c0428c9a73ef6708d8dc83e079cd49
-        checksum/config.yaml: 0a1a428135a3b30d2eacbb2d6e489ffa3b0ae13774d1a6725058e62ddd35f5f4
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
+        apparmor.security.beta.kubernetes.io/<name>: localhost/my-profile
       labels:
         app: my-sentry
@@ -33,9 +36,7 @@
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
@@ -50,4 +51,14 @@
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
@@ -57,23 +68,41 @@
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
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+        apparmorProfile: localhost/my-profile
       volumes:
-      - name: config
-        configMap:
+      - configMap:
           name: my-sentry-snuba
+        name: config
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,17 +2,19 @@
 kind: Deployment
 metadata:
-  name: my-sentry-snuba-group-attributes-consumer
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
+  name: my-sentry-snuba-group-attributes-consumer
+  namespace: my-namespace
 spec:
+  replicas: 1
   revisionHistoryLimit: 10
   selector:
@@ -21,10 +23,10 @@
       release: my-sentry
       role: snuba-group-attributes-consumer
-  replicas: 1
   template:
     metadata:
       annotations:
+        checksum/config.yaml: 0a1a428135a3b30d2eacbb2d6e489ffa3b0ae13774d1a6725058e62ddd35f5f4
         checksum/snubaSettingsPy: d5f85a6a8afbc55eebe23801e1a51a0fb4c0428c9a73ef6708d8dc83e079cd49
-        checksum/config.yaml: 0a1a428135a3b30d2eacbb2d6e489ffa3b0ae13774d1a6725058e62ddd35f5f4
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app: my-sentry
@@ -34,8 +36,5 @@
       affinity: null
       containers:
-      - name: sentry-snuba
-        image: getsentry/snuba:24.7.1
-        imagePullPolicy: IfNotPresent
-        command:
+      - command:
         - snuba
         - consumer
@@ -50,4 +49,14 @@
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
@@ -57,23 +66,34 @@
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
       - command:
@@ -66,4 +67,11 @@
           initialDelaySeconds: 5
           periodSeconds: 320
+        readinessProbe:
+          exec:
+            command:
+            - cat
+            - /tmp/health.txt
+          initialDelaySeconds: 5
+          periodSeconds: 320
         name: sentry-snuba
         ports:
@@ -83,17 +91,16 @@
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
-      automountServiceAccountToken: false
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -29,4 +29,5 @@
         checksum/snubaSettingsPy: d5f85a6a8afbc55eebe23801e1a51a0fb4c0428c9a73ef6708d8dc83e079cd49
         seccomp.security.alpha.kubernetes.io/pod: runtime/default
+        apparmor.security.beta.kubernetes.io/<name>: localhost/my-profile
       labels:
         app: my-sentry
@@ -67,4 +68,7 @@
           initialDelaySeconds: 5
           periodSeconds: 320
+        name: sentry-snuba
+        ports:
+        - containerPort: 1218
         readinessProbe:
           exec:
@@ -74,7 +78,4 @@
           initialDelaySeconds: 5
           periodSeconds: 320
-        name: sentry-snuba
-        ports:
-        - containerPort: 1218
         resources:
           limits:
@@ -101,4 +102,5 @@
         seccompProfile:
           type: RuntimeDefault
+        apparmorProfile: localhost/my-profile
       volumes:
       - configMap:
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -26,8 +26,8 @@
     metadata:
       annotations:
+        apparmor.security.beta.kubernetes.io/<name>: localhost/my-profile
         checksum/config.yaml: 0a1a428135a3b30d2eacbb2d6e489ffa3b0ae13774d1a6725058e62ddd35f5f4
         checksum/snubaSettingsPy: d5f85a6a8afbc55eebe23801e1a51a0fb4c0428c9a73ef6708d8dc83e079cd49
         seccomp.security.alpha.kubernetes.io/pod: runtime/default
-        apparmor.security.beta.kubernetes.io/<name>: localhost/my-profile
       labels:
         app: my-sentry
@@ -98,9 +98,9 @@
           readOnly: true
       securityContext:
+        apparmorProfile: localhost/my-profile
         runAsNonRoot: true
         runAsUser: 10000
         seccompProfile:
           type: RuntimeDefault
-        apparmorProfile: localhost/my-profile
       volumes:
       - configMap:
```
</details>

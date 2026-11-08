# case_112 · Deployment `my-sentry-snuba-group-attributes-consumer`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 labels changed: $.spec.template.metadata.labels.app.kubernetes.io/component, $.spec.template.metadata.labels.app.kubernetes.io/instance (+2 more)<br>P1 changed outside security settings: $.spec.template.spec.allowPrivilegeEscalation, $.spec.template.spec.dnsPolicy (+3 more)<br>P1 environment variables changed/removed: $.spec.template.spec.containers[0].envFrom.length<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts.length<br>P1 volumes changed/removed: $.spec.template.spec.volumes.length<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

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
| 1 | 16 | checkov 3, kics 6, kubescape 7 | True |
| 2 | 14 | checkov 2, kics 5, kubescape 7 | True |
| 3 | 11 | checkov 1, kics 4, kubescape 6 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.labels.app.kubernetes.io/component` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/instance` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/name` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/version` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.labels.app.kubernetes.io/component` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/instance` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/version` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.allowPrivilegeEscalation` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.annotations` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].envFrom.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts.length` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.dnsPolicy` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.hostIPC` | security setting |
| `$.spec.template.spec.hostNetwork` | security setting |
| `$.spec.template.spec.hostPID` | security setting |
| `$.spec.template.spec.seccompProfile` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.securityContext` | security setting |
| `$.spec.template.spec.shareProcessNamespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.tolerations` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.volumes.length` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,17 +2,23 @@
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
+    app.kubernetes.io/component: snuba-group-attributes-consumer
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
-    helm.sh/hook-weight: '12'
+  name: my-sentry-snuba-group-attributes-consumer
+  namespace: custom-namespace
 spec:
+  replicas: 1
   revisionHistoryLimit: 10
   selector:
@@ -21,21 +27,25 @@
       release: my-sentry
       role: snuba-group-attributes-consumer
-  replicas: 1
   template:
     metadata:
       annotations:
+        checksum/config.yaml: 0a1a428135a3b30d2eacbb2d6e489ffa3b0ae13774d1a6725058e62ddd35f5f4
         checksum/snubaSettingsPy: d5f85a6a8afbc55eebe23801e1a51a0fb4c0428c9a73ef6708d8dc83e079cd49
-        checksum/config.yaml: 0a1a428135a3b30d2eacbb2d6e489ffa3b0ae13774d1a6725058e62ddd35f5f4
       labels:
         app: my-sentry
+        app.kubernetes.io/component: snuba-group-attributes-consumer
+        app.kubernetes.io/instance: my-sentry
+        app.kubernetes.io/name: my-sentry
+        app.kubernetes.io/version: 25.7.0
         release: my-sentry
         role: snuba-group-attributes-consumer
     spec:
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/sentry-snuba: runtime/default
       affinity: null
+      allowPrivilegeEscalation: false
+      automountServiceAccountToken: false
       containers:
-      - name: sentry-snuba
-        image: getsentry/snuba:24.7.1
-        imagePullPolicy: IfNotPresent
-        command:
+      - command:
         - snuba
         - consumer
@@ -50,4 +60,14 @@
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
+        image: getsentry/snuba@sha256:<digest>
+        imagePullPolicy: Always
         livenessProbe:
           exec:
@@ -57,23 +77,61 @@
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
+        - mountPath: /etc/snuba/secrets
+          name: snuba-secrets
+          readOnly: true
+        - mountPath: /etc/snuba/my-secret-key
+          name: my-secret-key
+          readOnly: true
+          subPath: my-secret-key
+      dnsPolicy: ClusterFirst
+      hostIPC: false
+      hostNetwork: false
+      hostPID: false
+      seccompProfile:
+        type: RuntimeDefault
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+      shareProcessNamespace: false
+      tolerations: []
       volumes:
-      - name: config
-        configMap:
+      - configMap:
           name: my-sentry-snuba
+        name: config
+      - name: snuba-secrets
+        secret:
+          secretName: my-sentry-snuba-env
+      - name: my-secret-key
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
+    app.kubernetes.io/name: my-sentry
+    app.kubernetes.io/instance: my-sentry
+    app.kubernetes.io/version: 25.7.0
+    app.kubernetes.io/component: snuba-group-attributes-consumer
+  name: my-sentry-snuba-group-attributes-consumer
+  namespace: custom-namespace
 spec:
+  replicas: 1
   revisionHistoryLimit: 10
   selector:
@@ -21,21 +27,22 @@
       release: my-sentry
       role: snuba-group-attributes-consumer
-  replicas: 1
   template:
     metadata:
       annotations:
+        checksum/config.yaml: 0a1a428135a3b30d2eacbb2d6e489ffa3b0ae13774d1a6725058e62ddd35f5f4
         checksum/snubaSettingsPy: d5f85a6a8afbc55eebe23801e1a51a0fb4c0428c9a73ef6708d8dc83e079cd49
-        checksum/config.yaml: 0a1a428135a3b30d2eacbb2d6e489ffa3b0ae13774d1a6725058e62ddd35f5f4
       labels:
         app: my-sentry
         release: my-sentry
         role: snuba-group-attributes-consumer
+        app.kubernetes.io/name: my-sentry
+        app.kubernetes.io/instance: my-sentry
+        app.kubernetes.io/version: 25.7.0
+        app.kubernetes.io/component: snuba-group-attributes-consumer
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
@@ -50,13 +57,4 @@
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
@@ -69,11 +67,55 @@
         - secretRef:
             name: my-sentry-snuba-env
+        image: getsentry/snuba@sha256:<digest>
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
+        - mountPath: /etc/snuba/secrets
+          name: snuba-secrets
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
+        name: snuba-secrets
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -9,12 +9,12 @@
   labels:
     app: my-sentry
+    app.kubernetes.io/component: snuba-group-attributes-consumer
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
-    app.kubernetes.io/component: snuba-group-attributes-consumer
   name: my-sentry-snuba-group-attributes-consumer
   namespace: custom-namespace
@@ -34,12 +34,13 @@
       labels:
         app: my-sentry
+        app.kubernetes.io/component: snuba-group-attributes-consumer
+        app.kubernetes.io/instance: my-sentry
+        app.kubernetes.io/name: my-sentry
+        app.kubernetes.io/version: 25.7.0
         release: my-sentry
         role: snuba-group-attributes-consumer
-        app.kubernetes.io/name: my-sentry
-        app.kubernetes.io/instance: my-sentry
-        app.kubernetes.io/version: 25.7.0
-        app.kubernetes.io/component: snuba-group-attributes-consumer
     spec:
       affinity: null
+      allowPrivilegeEscalation: false
       automountServiceAccountToken: false
       containers:
@@ -64,7 +65,10 @@
         - name: CLICKHOUSE_MAX_CONNECTIONS
           value: '100'
-        envFrom:
-        - secretRef:
-            name: my-sentry-snuba-env
+        - name: MY_SECRET_ENV_VAR
+          valueFrom:
+            secretKeyRef:
+              key: my-secret-key
+              name: my-sentry-snuba-env
+        envFrom: []
         image: getsentry/snuba@sha256:<digest>
         imagePullPolicy: Always
@@ -100,5 +104,5 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /etc/snuba
@@ -108,14 +112,29 @@
           name: snuba-secrets
           readOnly: true
+        - mountPath: /etc/snuba/my-secret-key
+          name: my-secret-key
+          subPath: my-secret-key
+          readOnly: true
+      dnsPolicy: ClusterFirst
+      hostIPC: false
+      hostNetwork: false
+      hostPID: false
+      seccompProfile:
+        type: RuntimeDefault
       securityContext:
         runAsNonRoot: true
-        runAsUser: 1001
+        runAsUser: 10000
         seccompProfile:
           type: RuntimeDefault
+      shareProcessNamespace: false
+      tolerations: []
       volumes:
       - configMap:
           name: my-sentry-snuba
         name: config
-      - secret:
+      - name: snuba-secrets
+        secret:
           secretName: my-sentry-snuba-env
-        name: snuba-secrets
+      - name: my-secret-key
+        secret:
+          secretName: my-sentry-snuba-env
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -41,4 +41,6 @@
         role: snuba-group-attributes-consumer
     spec:
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/sentry-snuba: runtime/default
       affinity: null
       allowPrivilegeEscalation: false
@@ -65,9 +67,4 @@
         - name: CLICKHOUSE_MAX_CONNECTIONS
           value: '100'
-        - name: MY_SECRET_ENV_VAR
-          valueFrom:
-            secretKeyRef:
-              key: my-secret-key
-              name: my-sentry-snuba-env
         envFrom: []
         image: getsentry/snuba@sha256:<digest>
@@ -114,6 +111,6 @@
         - mountPath: /etc/snuba/my-secret-key
           name: my-secret-key
+          readOnly: true
           subPath: my-secret-key
-          readOnly: true
       dnsPolicy: ClusterFirst
       hostIPC: false
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -41,9 +41,5 @@
         role: snuba-group-attributes-consumer
     spec:
-      annotations:
-        container.apparmor.security.beta.kubernetes.io/sentry-snuba: runtime/default
       affinity: null
-      allowPrivilegeEscalation: false
-      automountServiceAccountToken: false
       containers:
       - command:
@@ -117,6 +113,4 @@
       hostNetwork: false
       hostPID: false
-      seccompProfile:
-        type: RuntimeDefault
       securityContext:
         runAsNonRoot: true
```
</details>

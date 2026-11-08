# case_006 · Deployment `my-sentry-snuba-generic-metrics-sets-consumer`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 changed outside security settings: $.spec.template.spec.affinity<br>P1 container image changed: $.spec.template.spec.containers[0].image |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.spec.affinity` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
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
@@ -32,10 +33,12 @@
         role: snuba-generic-metrics-sets-consumer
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
         - consumer
@@ -50,13 +53,4 @@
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
@@ -69,11 +63,44 @@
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
+          initialDelaySeconds: 10
+          periodSeconds: 30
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

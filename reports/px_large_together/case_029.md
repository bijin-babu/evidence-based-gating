# case_029 · StatefulSet `my-keydb`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 changed outside security settings: $.spec.podDisruptionBudget<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 14 | 1 |
| kics | 21 | 7 |
| kubescape | 21 | 7 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 56 | checkov 14, kics 21, kubescape 21 | False |
| 1 | 17 | checkov 2, kics 8, kubescape 7 | True |
| 2 | 15 | checkov 1, kics 7, kubescape 7 | True |
| 3 | 15 | checkov 1, kics 7, kubescape 7 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.podDisruptionBudget` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,28 +2,32 @@
 kind: StatefulSet
 metadata:
+  labels:
+    app.kubernetes.io/instance: my-keydb
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: keydb
+    app.kubernetes.io/version: 6.3.2
+    helm.sh/chart: keydb-0.48.0
   name: my-keydb
-  labels:
-    helm.sh/chart: keydb-0.48.0
-    app.kubernetes.io/name: keydb
-    app.kubernetes.io/instance: my-keydb
-    app.kubernetes.io/version: 6.3.2
-    app.kubernetes.io/managed-by: Helm
+  namespace: my-namespace
 spec:
   replicas: 3
-  serviceName: my-keydb-headless
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-keydb
       app.kubernetes.io/name: keydb
-      app.kubernetes.io/instance: my-keydb
+  serviceName: my-keydb-headless
+  podDisruptionBudget:
+    minAvailable: 2
   template:
     metadata:
       annotations:
         checksum/secret-utils: 64522b126d5aadc998e3d4343a8355be4851950b9180d8df35d415aef8b3b4d7
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
+        app.kubernetes.io/instance: my-keydb
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: keydb
+        app.kubernetes.io/version: 6.3.2
         helm.sh/chart: keydb-0.48.0
-        app.kubernetes.io/name: keydb
-        app.kubernetes.io/instance: my-keydb
-        app.kubernetes.io/version: 6.3.2
-        app.kubernetes.io/managed-by: Helm
     spec:
       affinity:
@@ -43,23 +47,14 @@
               topologyKey: kubernetes.io/hostname
             weight: 100
+      automountServiceAccountToken: false
       containers:
-      - name: keydb
-        image: eqalpha/keydb:x86_64_v6.3.2
-        imagePullPolicy: IfNotPresent
-        command:
+      - command:
         - /utils/server.sh
         env:
         - name: REDIS_PORT
           value: '6379'
-        ports:
-        - name: keydb
-          containerPort: 6379
-          protocol: TCP
+        image: eqalpha/keydb@sha256:<image-digest>
+        imagePullPolicy: Always
         livenessProbe:
-          initialDelaySeconds: 20
-          periodSeconds: 5
-          timeoutSeconds: 6
-          successThreshold: 1
-          failureThreshold: 5
           exec:
             command:
@@ -67,10 +62,15 @@
             - -c
             - /health/ping_liveness_local.sh 5
-        readinessProbe:
+          failureThreshold: 5
           initialDelaySeconds: 20
           periodSeconds: 5
-          timeoutSeconds: 2
           successThreshold: 1
-          failureThreshold: 5
+          timeoutSeconds: 6
+        name: keydb
+        ports:
+        - containerPort: 6379
+          name: keydb
+          protocol: TCP
+        readinessProbe:
           exec:
             command:
@@ -78,8 +78,25 @@
             - -c
             - /health/ping_readiness_local.sh 1
+          failureThreshold: 5
+          initialDelaySeconds: 20
+          periodSeconds: 5
+          successThreshold: 1
+          timeoutSeconds: 2
+        resources:
+          limits:
+            cpu: 500m
+            memory: 1Gi
+          requests:
+            cpu: 250m
+            memory: 512Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
         startupProbe:
-          periodSeconds: 5
-          timeoutSeconds: 2
-          failureThreshold: 24
           exec:
             command:
@@ -87,33 +104,37 @@
             - -c
             - /health/ping_readiness_local.sh 1
-        resources: {}
-        securityContext: {}
+          failureThreshold: 24
+          periodSeconds: 5
+          timeoutSeconds: 2
         volumeMounts:
-        - name: health
-          mountPath: /health
-        - name: keydb-data
-          mountPath: /data
-        - name: utils
-          mountPath: /utils
+        - mountPath: /health
+          name: health
+        - mountPath: /data
+          name: keydb-data
+        - mountPath: /utils
+          name: utils
           readOnly: true
       imagePullSecrets: []
-      securityContext: {}
+      securityContext:
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       volumes:
-      - name: health
-        configMap:
+      - configMap:
+          defaultMode: 493
           name: my-keydb-health
-          defaultMode: 493
+        name: health
       - name: utils
         secret:
-          secretName: my-keydb-utils
           defaultMode: 493
           items:
           - key: server.sh
             path: server.sh
+          secretName: my-keydb-utils
   volumeClaimTemplates:
   - metadata:
-      name: keydb-data
       annotations: null
       labels: null
+      name: keydb-data
     spec:
       accessModes:
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,28 +2,30 @@
 kind: StatefulSet
 metadata:
+  labels:
+    app.kubernetes.io/instance: my-keydb
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: keydb
+    app.kubernetes.io/version: 6.3.2
+    helm.sh/chart: keydb-0.48.0
   name: my-keydb
-  labels:
-    helm.sh/chart: keydb-0.48.0
-    app.kubernetes.io/name: keydb
-    app.kubernetes.io/instance: my-keydb
-    app.kubernetes.io/version: 6.3.2
-    app.kubernetes.io/managed-by: Helm
+  namespace: my-namespace
 spec:
   replicas: 3
-  serviceName: my-keydb-headless
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-keydb
       app.kubernetes.io/name: keydb
-      app.kubernetes.io/instance: my-keydb
+  serviceName: my-keydb-headless
   template:
     metadata:
       annotations:
         checksum/secret-utils: 64522b126d5aadc998e3d4343a8355be4851950b9180d8df35d415aef8b3b4d7
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
+        app.kubernetes.io/instance: my-keydb
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: keydb
+        app.kubernetes.io/version: 6.3.2
         helm.sh/chart: keydb-0.48.0
-        app.kubernetes.io/name: keydb
-        app.kubernetes.io/instance: my-keydb
-        app.kubernetes.io/version: 6.3.2
-        app.kubernetes.io/managed-by: Helm
     spec:
       affinity:
@@ -44,22 +46,12 @@
             weight: 100
       containers:
-      - name: keydb
-        image: eqalpha/keydb:x86_64_v6.3.2
-        imagePullPolicy: IfNotPresent
-        command:
+      - command:
         - /utils/server.sh
         env:
         - name: REDIS_PORT
           value: '6379'
-        ports:
-        - name: keydb
-          containerPort: 6379
-          protocol: TCP
+        image: eqalpha/keydb@sha256:<image-digest>
+        imagePullPolicy: Always
         livenessProbe:
-          initialDelaySeconds: 20
-          periodSeconds: 5
-          timeoutSeconds: 6
-          successThreshold: 1
-          failureThreshold: 5
           exec:
             command:
@@ -67,10 +59,15 @@
             - -c
             - /health/ping_liveness_local.sh 5
-        readinessProbe:
+          failureThreshold: 5
           initialDelaySeconds: 20
           periodSeconds: 5
-          timeoutSeconds: 2
           successThreshold: 1
-          failureThreshold: 5
+          timeoutSeconds: 6
+        name: keydb
+        ports:
+        - containerPort: 6379
+          name: keydb
+          protocol: TCP
+        readinessProbe:
           exec:
             command:
@@ -78,8 +75,10 @@
             - -c
             - /health/ping_readiness_local.sh 1
+          failureThreshold: 5
+          initialDelaySeconds: 20
+          periodSeconds: 5
+          successThreshold: 1
+          timeoutSeconds: 2
         startupProbe:
-          periodSeconds: 5
-          timeoutSeconds: 2
-          failureThreshold: 24
           exec:
             command:
@@ -87,33 +86,53 @@
             - -c
             - /health/ping_readiness_local.sh 1
-        resources: {}
-        securityContext: {}
+          failureThreshold: 24
+          periodSeconds: 5
+          timeoutSeconds: 2
         volumeMounts:
-        - name: health
-          mountPath: /health
-        - name: keydb-data
-          mountPath: /data
-        - name: utils
-          mountPath: /utils
+        - mountPath: /health
+          name: health
+        - mountPath: /data
+          name: keydb-data
+        - mountPath: /utils
+          name: utils
           readOnly: true
+        resources:
+          limits:
+            cpu: 500m
+            memory: 1Gi
+          requests:
+            cpu: 250m
+            memory: 512Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
       imagePullSecrets: []
-      securityContext: {}
+      securityContext:
+        runAsUser: 1000
+        seccompProfile:
+          type: RuntimeDefault
+      automountServiceAccountToken: false
       volumes:
-      - name: health
-        configMap:
+      - configMap:
+          defaultMode: 493
           name: my-keydb-health
-          defaultMode: 493
+        name: health
       - name: utils
         secret:
-          secretName: my-keydb-utils
           defaultMode: 493
           items:
           - key: server.sh
             path: server.sh
+          secretName: my-keydb-utils
   volumeClaimTemplates:
   - metadata:
-      name: keydb-data
       annotations: null
       labels: null
+      name: keydb-data
     spec:
       accessModes:
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -45,4 +45,5 @@
               topologyKey: kubernetes.io/hostname
             weight: 100
+      automountServiceAccountToken: false
       containers:
       - command:
@@ -80,4 +81,19 @@
           successThreshold: 1
           timeoutSeconds: 2
+        resources:
+          limits:
+            cpu: 500m
+            memory: 1Gi
+          requests:
+            cpu: 250m
+            memory: 512Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
         startupProbe:
           exec:
@@ -97,25 +113,9 @@
           name: utils
           readOnly: true
-        resources:
-          limits:
-            cpu: 500m
-            memory: 1Gi
-          requests:
-            cpu: 250m
-            memory: 512Mi
-        securityContext:
-          allowPrivilegeEscalation: false
-          capabilities:
-            drop:
-            - ALL
-          readOnlyRootFilesystem: true
-          runAsNonRoot: true
-          runAsUser: 1000
       imagePullSecrets: []
       securityContext:
-        runAsUser: 1000
+        runAsUser: 10000
         seccompProfile:
           type: RuntimeDefault
-      automountServiceAccountToken: false
       volumes:
       - configMap:
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -17,4 +17,6 @@
       app.kubernetes.io/name: keydb
   serviceName: my-keydb-headless
+  podDisruptionBudget:
+    minAvailable: 2
   template:
     metadata:
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -11,4 +11,6 @@
   namespace: my-namespace
 spec:
+  podDisruptionBudget:
+    minAvailable: 2
   replicas: 3
   selector:
@@ -17,6 +19,4 @@
       app.kubernetes.io/name: keydb
   serviceName: my-keydb-headless
-  podDisruptionBudget:
-    minAvailable: 2
   template:
     metadata:
@@ -24,4 +24,7 @@
         checksum/secret-utils: 64522b126d5aadc998e3d4343a8355be4851950b9180d8df35d415aef8b3b4d7
         seccomp.security.alpha.kubernetes.io/pod: runtime/default
+        pod-security.kubernetes.io/enforce: baseline
+        pod-security.kubernetes.io/audit: restricted
+        pod-security.kubernetes.io/warn: restricted
       labels:
         app.kubernetes.io/instance: my-keydb
```
</details>

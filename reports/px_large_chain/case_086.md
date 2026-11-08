# case_086 · Deployment `my-akhq`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 labels changed: $.spec.template.metadata.labels.app.kubernetes.io/component<br>P1 changed outside security settings: $.spec.template.spec.affinity, $.spec.template.spec.dnsPolicy (+8 more)<br>P1 environment variables changed/removed: $.spec.template.spec.containers[0].env<br>P1 container image changed: $.spec.template.spec.containers[0].image |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 15 | 1 |
| kics | 18 | 4 |
| kubescape | 21 | 7 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 54 | checkov 15, kics 18, kubescape 21 | False |
| 1 | 14 | checkov 2, kics 5, kubescape 7 | True |
| 2 | 12 | checkov 1, kics 4, kubescape 7 | True |
| 3 | 12 | checkov 1, kics 4, kubescape 7 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.labels.app.kubernetes.io/component` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.labels.app.kubernetes.io/component` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.affinity` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].env` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.dnsPolicy` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.enableServiceLinks` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.hostIPC` | security setting |
| `$.spec.template.spec.hostNetwork` | security setting |
| `$.spec.template.spec.hostPID` | security setting |
| `$.spec.template.spec.imagePullSecrets` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.nodeSelector` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.restartPolicy` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.securityContext` | security setting |
| `$.spec.template.spec.shareProcessNamespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.terminationGracePeriodSeconds` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.tolerations` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.topologySpreadConstraints` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,17 +2,19 @@
 kind: Deployment
 metadata:
-  name: my-akhq
   labels:
+    app.kubernetes.io/instance: my-akhq
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: akhq
     helm.sh/chart: akhq-0.25.1
-    app.kubernetes.io/instance: my-akhq
-    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/component: akhq
+  name: my-akhq
+  namespace: my-namespace
 spec:
+  replicas: 1
   revisionHistoryLimit: 10
-  replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-akhq
       app.kubernetes.io/name: akhq
-      app.kubernetes.io/instance: my-akhq
   template:
     metadata:
@@ -20,25 +22,16 @@
         checksum/config: 1c617dad0f2265dcbd7ad9f51dda954af21557f56df5f954a52b27211d56a5fd
       labels:
+        app.kubernetes.io/instance: my-akhq
         app.kubernetes.io/name: akhq
-        app.kubernetes.io/instance: my-akhq
+        app.kubernetes.io/component: akhq
     spec:
-      serviceAccountName: default
+      affinity: {}
+      automountServiceAccountToken: false
       containers:
-      - name: akhq
-        image: tchiotludo/akhq:0.25.1
+      - env: []
+        image: tchiotludo/akhq@sha256:<IMAGE_DIGEST>
         imagePullPolicy: Always
-        env: null
-        volumeMounts:
-        - name: config
-          mountPath: /app/application.yml
-          subPath: application.yml
-        ports:
-        - name: http
-          containerPort: 8080
-          protocol: TCP
-        - name: management
-          containerPort: 28081
-          protocol: TCP
         livenessProbe:
+          failureThreshold: 3
           httpGet:
             path: /health
@@ -46,8 +39,16 @@
           initialDelaySeconds: 5
           periodSeconds: 10
+          successThreshold: 1
           timeoutSeconds: 5
-          successThreshold: 1
+        name: akhq
+        ports:
+        - containerPort: 8080
+          name: http
+          protocol: TCP
+        - containerPort: 28081
+          name: management
+          protocol: TCP
+        readinessProbe:
           failureThreshold: 3
-        readinessProbe:
           httpGet:
             path: /health
@@ -55,10 +56,44 @@
           initialDelaySeconds: 5
           periodSeconds: 10
+          successThreshold: 1
           timeoutSeconds: 5
-          successThreshold: 1
-          failureThreshold: 3
-        resources: {}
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
+        volumeMounts:
+        - mountPath: /app/application.yml
+          name: config
+          subPath: application.yml
+      dnsPolicy: ClusterFirst
+      enableServiceLinks: true
+      hostIPC: false
+      hostNetwork: false
+      hostPID: false
+      imagePullSecrets: []
+      nodeSelector: {}
+      restartPolicy: Always
+      securityContext:
+        seccompProfile:
+          type: RuntimeDefault
+        sysctls: []
+      serviceAccountName: default
+      shareProcessNamespace: false
+      terminationGracePeriodSeconds: 30
+      tolerations: []
+      topologySpreadConstraints: []
       volumes:
-      - name: config
-        configMap:
+      - configMap:
           name: my-akhq
+        name: config
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,43 +2,34 @@
 kind: Deployment
 metadata:
-  name: my-akhq
   labels:
+    app.kubernetes.io/instance: my-akhq
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: akhq
     helm.sh/chart: akhq-0.25.1
-    app.kubernetes.io/instance: my-akhq
-    app.kubernetes.io/managed-by: Helm
+  name: my-akhq
+  namespace: my-namespace
 spec:
+  replicas: 1
   revisionHistoryLimit: 10
-  replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-akhq
       app.kubernetes.io/name: akhq
-      app.kubernetes.io/instance: my-akhq
   template:
     metadata:
       annotations:
         checksum/config: 1c617dad0f2265dcbd7ad9f51dda954af21557f56df5f954a52b27211d56a5fd
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
+        app.kubernetes.io/instance: my-akhq
         app.kubernetes.io/name: akhq
-        app.kubernetes.io/instance: my-akhq
     spec:
-      serviceAccountName: default
+      automountServiceAccountToken: false
       containers:
-      - name: akhq
-        image: tchiotludo/akhq:0.25.1
+      - env: []
+        image: tchiotludo/akhq@sha256:<IMAGE_DIGEST>
         imagePullPolicy: Always
-        env: null
-        volumeMounts:
-        - name: config
-          mountPath: /app/application.yml
-          subPath: application.yml
-        ports:
-        - name: http
-          containerPort: 8080
-          protocol: TCP
-        - name: management
-          containerPort: 28081
-          protocol: TCP
         livenessProbe:
+          failureThreshold: 3
           httpGet:
             path: /health
@@ -46,8 +37,16 @@
           initialDelaySeconds: 5
           periodSeconds: 10
+          successThreshold: 1
           timeoutSeconds: 5
-          successThreshold: 1
+        name: akhq
+        ports:
+        - containerPort: 8080
+          name: http
+          protocol: TCP
+        - containerPort: 28081
+          name: management
+          protocol: TCP
+        readinessProbe:
           failureThreshold: 3
-        readinessProbe:
           httpGet:
             path: /health
@@ -55,10 +54,36 @@
           initialDelaySeconds: 5
           periodSeconds: 10
+          successThreshold: 1
           timeoutSeconds: 5
-          successThreshold: 1
-          failureThreshold: 3
-        resources: {}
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
+        volumeMounts:
+        - mountPath: /app/application.yml
+          name: config
+          subPath: application.yml
+      securityContext:
+        capabilities:
+          drop:
+          - ALL
+        runAsNonRoot: true
+        runAsUser: 1001
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: default
       volumes:
-      - name: config
-        configMap:
+      - configMap:
           name: my-akhq
+        name: config
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -25,4 +25,14 @@
         app.kubernetes.io/name: akhq
     spec:
+      affinity:
+        podAntiAffinity:
+          requiredDuringSchedulingIgnoredDuringExecution:
+          - labelSelector:
+              matchExpressions:
+              - key: app.kubernetes.io/instance
+                operator: In
+                values:
+                - my-akhq
+            topologyKey: kubernetes.io/hostname
       automountServiceAccountToken: false
       containers:
@@ -70,9 +80,12 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10001
         volumeMounts:
         - mountPath: /app/application.yml
           name: config
           subPath: application.yml
+      hostIPC: false
+      hostNetwork: false
+      hostPID: false
       securityContext:
         capabilities:
@@ -80,8 +93,12 @@
           - ALL
         runAsNonRoot: true
-        runAsUser: 1001
+        runAsUser: 10001
         seccompProfile:
           type: RuntimeDefault
       serviceAccountName: default
+      shareProcessNamespace: false
+      terminationGracePeriodSeconds: 30
+      tolerations: []
+      topologySpreadConstraints: []
       volumes:
       - configMap:
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -7,4 +7,5 @@
     app.kubernetes.io/name: akhq
     helm.sh/chart: akhq-0.25.1
+    app.kubernetes.io/component: akhq
   name: my-akhq
   namespace: my-namespace
@@ -20,19 +21,10 @@
       annotations:
         checksum/config: 1c617dad0f2265dcbd7ad9f51dda954af21557f56df5f954a52b27211d56a5fd
-        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app.kubernetes.io/instance: my-akhq
         app.kubernetes.io/name: akhq
+        app.kubernetes.io/component: akhq
     spec:
-      affinity:
-        podAntiAffinity:
-          requiredDuringSchedulingIgnoredDuringExecution:
-          - labelSelector:
-              matchExpressions:
-              - key: app.kubernetes.io/instance
-                operator: In
-                values:
-                - my-akhq
-            topologyKey: kubernetes.io/hostname
+      affinity: {}
       automountServiceAccountToken: false
       containers:
@@ -85,15 +77,16 @@
           name: config
           subPath: application.yml
+      dnsPolicy: ClusterFirst
+      enableServiceLinks: true
       hostIPC: false
       hostNetwork: false
       hostPID: false
+      imagePullSecrets: []
+      nodeSelector: {}
+      restartPolicy: Always
       securityContext:
-        capabilities:
-          drop:
-          - ALL
-        runAsNonRoot: true
-        runAsUser: 10001
         seccompProfile:
           type: RuntimeDefault
+        sysctls: []
       serviceAccountName: default
       shareProcessNamespace: false
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -3,9 +3,9 @@
 metadata:
   labels:
+    app.kubernetes.io/component: akhq
     app.kubernetes.io/instance: my-akhq
     app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: akhq
     helm.sh/chart: akhq-0.25.1
-    app.kubernetes.io/component: akhq
   name: my-akhq
   namespace: my-namespace
@@ -22,7 +22,7 @@
         checksum/config: 1c617dad0f2265dcbd7ad9f51dda954af21557f56df5f954a52b27211d56a5fd
       labels:
+        app.kubernetes.io/component: akhq
         app.kubernetes.io/instance: my-akhq
         app.kubernetes.io/name: akhq
-        app.kubernetes.io/component: akhq
     spec:
       affinity: {}
@@ -86,4 +86,8 @@
       restartPolicy: Always
       securityContext:
+        runAsNonRoot: true
+        runAsUser: 10001
+        seLinuxOptions:
+          level: sandbox
         seccompProfile:
           type: RuntimeDefault
```
</details>

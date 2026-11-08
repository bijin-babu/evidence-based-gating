# case_016 · Deployment `my-okteto-reloader`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 13 | 1 |
| kics | 16 | 4 |
| kubescape | 19 | 7 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 48 | checkov 13, kics 16, kubescape 19 | False |
| 1 | 12 | checkov 1, kics 4, kubescape 7 | True |
| 2 | 12 | checkov 1, kics 4, kubescape 7 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -3,17 +3,17 @@
 metadata:
   annotations:
+    meta.helm.sh/release-name: my-okteto
     meta.helm.sh/release-namespace: default
-    meta.helm.sh/release-name: my-okteto
   labels:
     app: my-okteto-reloader
+    app.kubernetes.io/managed-by: Helm
     chart: reloader-1.0.119
+    group: com.stakater.platform
+    heritage: Helm
+    provider: stakater
     release: my-okteto
-    heritage: Helm
-    app.kubernetes.io/managed-by: Helm
-    group: com.stakater.platform
-    provider: stakater
     version: v1.0.119
   name: my-okteto-reloader
-  namespace: default
+  namespace: my-namespace
 spec:
   replicas: 1
@@ -27,16 +27,16 @@
       labels:
         app: my-okteto-reloader
+        app.kubernetes.io/managed-by: Helm
         chart: reloader-1.0.119
+        group: com.stakater.platform
+        heritage: Helm
+        provider: stakater
         release: my-okteto
-        heritage: Helm
-        app.kubernetes.io/managed-by: Helm
-        group: com.stakater.platform
-        provider: stakater
         version: v1.0.119
     spec:
+      automountServiceAccountToken: false
       containers:
-      - image: ghcr.io/stakater/reloader:v1.0.119
-        imagePullPolicy: IfNotPresent
-        name: my-okteto-reloader
+      - args:
+        - --resources-to-ignore=configMaps
         env:
         - name: KUBERNETES_NAMESPACE
@@ -44,28 +44,45 @@
             fieldRef:
               fieldPath: metadata.namespace
-        ports:
-        - name: http
-          containerPort: 9090
+        image: ghcr.io/stakater/reloader@sha256:<image-digest>
+        imagePullPolicy: Always
         livenessProbe:
+          failureThreshold: 5
           httpGet:
             path: /live
             port: http
-          timeoutSeconds: 5
-          failureThreshold: 5
+          initialDelaySeconds: 10
           periodSeconds: 10
           successThreshold: 1
-          initialDelaySeconds: 10
+          timeoutSeconds: 5
+        name: my-okteto-reloader
+        ports:
+        - containerPort: 9090
+          name: http
         readinessProbe:
+          failureThreshold: 5
           httpGet:
             path: /metrics
             port: http
-          timeoutSeconds: 5
-          failureThreshold: 5
+          initialDelaySeconds: 10
           periodSeconds: 10
           successThreshold: 1
-          initialDelaySeconds: 10
-        securityContext: {}
-        args:
-        - --resources-to-ignore=configMaps
+          timeoutSeconds: 5
+        resources:
+          limits:
+            cpu: 500m
+            memory: 256Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 65534
+          seccompProfile:
+            type: RuntimeDefault
       securityContext:
         runAsNonRoot: true
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -3,17 +3,17 @@
 metadata:
   annotations:
+    meta.helm.sh/release-name: my-okteto
     meta.helm.sh/release-namespace: default
-    meta.helm.sh/release-name: my-okteto
   labels:
     app: my-okteto-reloader
+    app.kubernetes.io/managed-by: Helm
     chart: reloader-1.0.119
+    group: com.stakater.platform
+    heritage: Helm
+    provider: stakater
     release: my-okteto
-    heritage: Helm
-    app.kubernetes.io/managed-by: Helm
-    group: com.stakater.platform
-    provider: stakater
     version: v1.0.119
   name: my-okteto-reloader
-  namespace: default
+  namespace: my-namespace
 spec:
   replicas: 1
@@ -27,16 +27,15 @@
       labels:
         app: my-okteto-reloader
+        app.kubernetes.io/managed-by: Helm
         chart: reloader-1.0.119
+        group: com.stakater.platform
+        heritage: Helm
+        provider: stakater
         release: my-okteto
-        heritage: Helm
-        app.kubernetes.io/managed-by: Helm
-        group: com.stakater.platform
-        provider: stakater
         version: v1.0.119
     spec:
       containers:
-      - image: ghcr.io/stakater/reloader:v1.0.119
-        imagePullPolicy: IfNotPresent
-        name: my-okteto-reloader
+      - args:
+        - --resources-to-ignore=configMaps
         env:
         - name: KUBERNETES_NAMESPACE
@@ -44,28 +43,45 @@
             fieldRef:
               fieldPath: metadata.namespace
-        ports:
-        - name: http
-          containerPort: 9090
+        image: ghcr.io/stakater/reloader@sha256:<image-digest>
+        imagePullPolicy: Always
         livenessProbe:
+          failureThreshold: 5
           httpGet:
             path: /live
             port: http
-          timeoutSeconds: 5
-          failureThreshold: 5
+          initialDelaySeconds: 10
           periodSeconds: 10
           successThreshold: 1
-          initialDelaySeconds: 10
+          timeoutSeconds: 5
+        name: my-okteto-reloader
+        ports:
+        - containerPort: 9090
+          name: http
         readinessProbe:
+          failureThreshold: 5
           httpGet:
             path: /metrics
             port: http
-          timeoutSeconds: 5
-          failureThreshold: 5
+          initialDelaySeconds: 10
           periodSeconds: 10
           successThreshold: 1
-          initialDelaySeconds: 10
-        securityContext: {}
-        args:
-        - --resources-to-ignore=configMaps
+          timeoutSeconds: 5
+        securityContext:
+          allowPrivilegeEscalation: false
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 65534
+          seccompProfile:
+            type: RuntimeDefault
+          capabilities:
+            drop:
+            - ALL
+        resources:
+          requests:
+            memory: 128Mi
+            cpu: 100m
+          limits:
+            memory: 256Mi
+            cpu: 500m
       securityContext:
         runAsNonRoot: true
@@ -74,2 +90,3 @@
           type: RuntimeDefault
       serviceAccountName: reloader
+      automountServiceAccountToken: false
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -35,4 +35,5 @@
         version: v1.0.119
     spec:
+      automountServiceAccountToken: false
       containers:
       - args:
@@ -67,6 +68,16 @@
           successThreshold: 1
           timeoutSeconds: 5
+        resources:
+          limits:
+            cpu: 500m
+            memory: 256Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
         securityContext:
           allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
           readOnlyRootFilesystem: true
           runAsNonRoot: true
@@ -74,14 +85,4 @@
           seccompProfile:
             type: RuntimeDefault
-          capabilities:
-            drop:
-            - ALL
-        resources:
-          requests:
-            memory: 128Mi
-            cpu: 100m
-          limits:
-            memory: 256Mi
-            cpu: 500m
       securityContext:
         runAsNonRoot: true
@@ -90,3 +91,2 @@
           type: RuntimeDefault
       serviceAccountName: reloader
-      automountServiceAccountToken: false
```
</details>

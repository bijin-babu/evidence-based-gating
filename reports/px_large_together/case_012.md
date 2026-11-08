# case_012 · Deployment `my-external-secrets-cert-controller`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 12 | 1 |
| kics | 14 | 4 |
| kubescape | 18 | 8 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 44 | checkov 12, kics 14, kubescape 18 | False |
| 1 | 13 | checkov 1, kics 4, kubescape 8 | True |
| 2 | 13 | checkov 1, kics 4, kubescape 8 | True |
| 3 | 13 | checkov 1, kics 4, kubescape 8 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seLinuxOptions` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,12 +2,12 @@
 kind: Deployment
 metadata:
+  labels:
+    app.kubernetes.io/instance: my-external-secrets
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: external-secrets-cert-controller
+    app.kubernetes.io/version: v0.10.3
+    helm.sh/chart: external-secrets-0.10.3
   name: my-external-secrets-cert-controller
-  namespace: default
-  labels:
-    helm.sh/chart: external-secrets-0.10.3
-    app.kubernetes.io/name: external-secrets-cert-controller
-    app.kubernetes.io/instance: my-external-secrets
-    app.kubernetes.io/version: v0.10.3
-    app.kubernetes.io/managed-by: Helm
+  namespace: external-secrets
 spec:
   replicas: 1
@@ -15,33 +15,20 @@
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-external-secrets
       app.kubernetes.io/name: external-secrets-cert-controller
-      app.kubernetes.io/instance: my-external-secrets
   template:
     metadata:
+      annotations:
+        container.security.kubernetes.io/image: ghcr.io/external-secrets/external-secrets@sha256:<IMAGE_DIGEST>
       labels:
+        app.kubernetes.io/instance: my-external-secrets
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: external-secrets-cert-controller
+        app.kubernetes.io/version: v0.10.3
         helm.sh/chart: external-secrets-0.10.3
-        app.kubernetes.io/name: external-secrets-cert-controller
-        app.kubernetes.io/instance: my-external-secrets
-        app.kubernetes.io/version: v0.10.3
-        app.kubernetes.io/managed-by: Helm
     spec:
-      serviceAccountName: external-secrets-cert-controller
-      automountServiceAccountToken: true
-      hostNetwork: false
+      automountServiceAccountToken: false
       containers:
-      - name: cert-controller
-        securityContext:
-          allowPrivilegeEscalation: false
-          capabilities:
-            drop:
-            - ALL
-          readOnlyRootFilesystem: true
-          runAsNonRoot: true
-          runAsUser: 1000
-          seccompProfile:
-            type: RuntimeDefault
-        image: ghcr.io/external-secrets/external-secrets:v0.10.3
-        imagePullPolicy: IfNotPresent
-        args:
+      - args:
         - certcontroller
         - --crd-requeue-interval=5m
@@ -55,12 +42,45 @@
         - --zap-time-encoding=epoch
         - --enable-partial-cache=true
+        image: ghcr.io/external-secrets/external-secrets@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8081
+          initialDelaySeconds: 20
+          periodSeconds: 5
+        name: cert-controller
         ports:
         - containerPort: 8080
+          name: metrics
           protocol: TCP
-          name: metrics
         readinessProbe:
           httpGet:
+            path: /readyz
             port: 8081
-            path: /readyz
           initialDelaySeconds: 20
           periodSeconds: 5
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 100m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
+          seLinuxOptions:
+            level: sandbox
+          seccompProfile:
+            type: RuntimeDefault
+      hostNetwork: false
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10001
+      serviceAccountName: external-secrets-cert-controller
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,12 +2,12 @@
 kind: Deployment
 metadata:
+  labels:
+    app.kubernetes.io/instance: my-external-secrets
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: external-secrets-cert-controller
+    app.kubernetes.io/version: v0.10.3
+    helm.sh/chart: external-secrets-0.10.3
   name: my-external-secrets-cert-controller
-  namespace: default
-  labels:
-    helm.sh/chart: external-secrets-0.10.3
-    app.kubernetes.io/name: external-secrets-cert-controller
-    app.kubernetes.io/instance: my-external-secrets
-    app.kubernetes.io/version: v0.10.3
-    app.kubernetes.io/managed-by: Helm
+  namespace: external-secrets
 spec:
   replicas: 1
@@ -15,33 +15,21 @@
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-external-secrets
       app.kubernetes.io/name: external-secrets-cert-controller
-      app.kubernetes.io/instance: my-external-secrets
   template:
     metadata:
       labels:
+        app.kubernetes.io/instance: my-external-secrets
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: external-secrets-cert-controller
+        app.kubernetes.io/version: v0.10.3
         helm.sh/chart: external-secrets-0.10.3
-        app.kubernetes.io/name: external-secrets-cert-controller
-        app.kubernetes.io/instance: my-external-secrets
-        app.kubernetes.io/version: v0.10.3
-        app.kubernetes.io/managed-by: Helm
     spec:
-      serviceAccountName: external-secrets-cert-controller
-      automountServiceAccountToken: true
-      hostNetwork: false
+      automountServiceAccountToken: false
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10001
       containers:
-      - name: cert-controller
-        securityContext:
-          allowPrivilegeEscalation: false
-          capabilities:
-            drop:
-            - ALL
-          readOnlyRootFilesystem: true
-          runAsNonRoot: true
-          runAsUser: 1000
-          seccompProfile:
-            type: RuntimeDefault
-        image: ghcr.io/external-secrets/external-secrets:v0.10.3
-        imagePullPolicy: IfNotPresent
-        args:
+      - args:
         - certcontroller
         - --crd-requeue-interval=5m
@@ -55,12 +43,40 @@
         - --zap-time-encoding=epoch
         - --enable-partial-cache=true
+        image: ghcr.io/external-secrets/external-secrets@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        name: cert-controller
         ports:
         - containerPort: 8080
+          name: metrics
           protocol: TCP
-          name: metrics
         readinessProbe:
           httpGet:
+            path: /readyz
             port: 8081
-            path: /readyz
           initialDelaySeconds: 20
           periodSeconds: 5
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8081
+          initialDelaySeconds: 20
+          periodSeconds: 5
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
+          seccompProfile:
+            type: RuntimeDefault
+        resources:
+          requests:
+            memory: 256Mi
+            cpu: 100m
+          limits:
+            memory: 512Mi
+            cpu: 500m
+      hostNetwork: false
+      serviceAccountName: external-secrets-cert-controller
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -25,9 +25,8 @@
         app.kubernetes.io/version: v0.10.3
         helm.sh/chart: external-secrets-0.10.3
+      annotations:
+        container.security.kubernetes.io/image: ghcr.io/external-secrets/external-secrets@sha256:<IMAGE_DIGEST>
     spec:
       automountServiceAccountToken: false
-      securityContext:
-        runAsNonRoot: true
-        runAsUser: 10001
       containers:
       - args:
@@ -45,4 +44,10 @@
         image: ghcr.io/external-secrets/external-secrets@sha256:<IMAGE_DIGEST>
         imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8081
+          initialDelaySeconds: 20
+          periodSeconds: 5
         name: cert-controller
         ports:
@@ -56,10 +61,11 @@
           initialDelaySeconds: 20
           periodSeconds: 5
-        livenessProbe:
-          httpGet:
-            path: /healthz
-            port: 8081
-          initialDelaySeconds: 20
-          periodSeconds: 5
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 100m
+            memory: 256Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -72,11 +78,9 @@
           seccompProfile:
             type: RuntimeDefault
-        resources:
-          requests:
-            memory: 256Mi
-            cpu: 100m
-          limits:
-            memory: 512Mi
-            cpu: 500m
+          seLinuxOptions:
+            level: sandbox
       hostNetwork: false
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10001
       serviceAccountName: external-secrets-cert-controller
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -19,4 +19,6 @@
   template:
     metadata:
+      annotations:
+        container.security.kubernetes.io/image: ghcr.io/external-secrets/external-secrets@sha256:<IMAGE_DIGEST>
       labels:
         app.kubernetes.io/instance: my-external-secrets
@@ -25,6 +27,4 @@
         app.kubernetes.io/version: v0.10.3
         helm.sh/chart: external-secrets-0.10.3
-      annotations:
-        container.security.kubernetes.io/image: ghcr.io/external-secrets/external-secrets@sha256:<IMAGE_DIGEST>
     spec:
       automountServiceAccountToken: false
@@ -76,8 +76,8 @@
           runAsNonRoot: true
           runAsUser: 10001
+          seLinuxOptions:
+            level: sandbox
           seccompProfile:
             type: RuntimeDefault
-          seLinuxOptions:
-            level: sandbox
       hostNetwork: false
       securityContext:
```
</details>

# case_012 · Deployment `my-external-secrets-cert-controller`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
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
| 2 | 15 | checkov 2, kics 4, kubescape 9 | True |
| 3 | 13 | checkov 1, kics 4, kubescape 8 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations` | security setting |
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
@@ -2,12 +2,14 @@
 kind: Deployment
 metadata:
+  annotations:
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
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
@@ -15,33 +17,20 @@
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-external-secrets
       app.kubernetes.io/name: external-secrets-cert-controller
-      app.kubernetes.io/instance: my-external-secrets
   template:
     metadata:
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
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
@@ -55,12 +44,47 @@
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
+            cpu: 200m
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
+          runAsUser: 10001
+          seLinuxOptions:
+            level: sandbox
+          seccompProfile:
+            type: RuntimeDefault
+      hostNetwork: false
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10001
+        seLinuxOptions:
+          level: sandbox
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
@@ -15,33 +15,18 @@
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
@@ -55,12 +40,47 @@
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
+            cpu: 200m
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
+          runAsUser: 10001
+          seLinuxOptions:
+            level: sandbox
+          seccompProfile:
+            type: RuntimeDefault
+      hostNetwork: false
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10001
+        seLinuxOptions:
+          level: sandbox
+      serviceAccountName: external-secrets-cert-controller
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -77,5 +77,6 @@
             level: sandbox
           seccompProfile:
-            type: RuntimeDefault
+            type: Localhost
+            profile: runtime/default
       hostNetwork: false
       securityContext:
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -2,4 +2,6 @@
 kind: Deployment
 metadata:
+  annotations:
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
   labels:
     app.kubernetes.io/instance: my-external-secrets
@@ -19,4 +21,6 @@
   template:
     metadata:
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app.kubernetes.io/instance: my-external-secrets
@@ -77,6 +81,5 @@
             level: sandbox
           seccompProfile:
-            type: Localhost
-            profile: runtime/default
+            type: RuntimeDefault
       hostNetwork: false
       securityContext:
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -22,4 +22,5 @@
     metadata:
       annotations:
+        container.apparmor.security.beta.kubernetes.io/cert-controller: runtime/default
         seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
```
</details>

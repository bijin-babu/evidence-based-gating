# case_012 · Deployment `my-external-secrets-cert-controller`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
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
+  namespace: custom-namespace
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
+        runAsUser: 10000
+        runAsNonRoot: true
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
+        image: ghcr.io/external-secrets/external-secrets@sha256:<image-digest>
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
+          runAsUser: 10000
+          seccompProfile:
+            type: RuntimeDefault
+        resources:
+          requests:
+            memory: 128Mi
+            cpu: 250m
+          limits:
+            memory: 256Mi
+            cpu: 500m
+      hostNetwork: false
+      serviceAccountName: external-secrets-cert-controller
```

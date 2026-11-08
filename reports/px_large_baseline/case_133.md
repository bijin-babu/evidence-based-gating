# case_133 · Deployment `my-emissary-ingress-agent`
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
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,38 +2,32 @@
 kind: Deployment
 metadata:
+  labels:
+    app.kubernetes.io/instance: my-emissary-ingress
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: my-emissary-ingress-agent
+    app.kubernetes.io/part-of: my-emissary-ingress
+    helm.sh/chart: emissary-ingress-8.9.1
+    product: aes
   name: my-emissary-ingress-agent
-  namespace: default
-  labels:
-    app.kubernetes.io/name: my-emissary-ingress-agent
-    helm.sh/chart: emissary-ingress-8.9.1
-    app.kubernetes.io/instance: my-emissary-ingress
-    app.kubernetes.io/part-of: my-emissary-ingress
-    app.kubernetes.io/managed-by: Helm
-    product: aes
+  namespace: custom-namespace
 spec:
+  progressDeadlineSeconds: 600
   replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-emissary-ingress
       app.kubernetes.io/name: my-emissary-ingress-agent
-      app.kubernetes.io/instance: my-emissary-ingress
   template:
     metadata:
       labels:
+        app.kubernetes.io/instance: my-emissary-ingress
+        app.kubernetes.io/managed-by: Helm
         app.kubernetes.io/name: my-emissary-ingress-agent
+        app.kubernetes.io/part-of: my-emissary-ingress
         helm.sh/chart: emissary-ingress-8.9.1
-        app.kubernetes.io/instance: my-emissary-ingress
-        app.kubernetes.io/part-of: my-emissary-ingress
-        app.kubernetes.io/managed-by: Helm
         product: aes
     spec:
-      serviceAccountName: my-emissary-ingress-agent
       containers:
-      - name: agent
-        image: docker.io/ambassador/ambassador-agent:1.0.14
-        imagePullPolicy: IfNotPresent
-        ports:
-        - containerPort: 8080
-          name: http
-        env:
+      - env:
         - name: AGENT_NAMESPACE
           valueFrom:
@@ -50,3 +44,42 @@
         - name: AES_DIAGNOSTICS_URL
           value: http://my-emissary-ingress-admin.default:8877/ambassador/v0/diag/?json=true
-  progressDeadlineSeconds: 600
+        image: docker.io/ambassador/ambassador-agent@sha256:<image-digest>
+        imagePullPolicy: Always
+        name: agent
+        ports:
+        - containerPort: 8080
+          name: http
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 5
+          periodSeconds: 10
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 15
+          periodSeconds: 20
+        securityContext:
+          runAsNonRoot: true
+          runAsUser: 1000
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          allowPrivilegeEscalation: false
+        resources:
+          requests:
+            cpu: 100m
+            memory: 128Mi
+          limits:
+            cpu: 200m
+            memory: 256Mi
+      serviceAccountName: my-emissary-ingress-agent
+      automountServiceAccountToken: false
+      securityContext:
+        runAsUser: 10000
+        runAsNonRoot: true
+        seccompProfile:
+          type: RuntimeDefault
```

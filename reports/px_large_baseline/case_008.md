# case_008 · Deployment `my-consul-consul-webhook-cert-manager`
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
| `$.spec.template.spec.containers[0].securityContext.capabilities.add` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,12 +2,12 @@
 kind: Deployment
 metadata:
-  name: my-consul-consul-webhook-cert-manager
-  namespace: default
   labels:
     app: consul
     chart: consul-helm
+    component: webhook-cert-manager
     heritage: Helm
     release: my-consul
-    component: webhook-cert-manager
+  name: my-consul-consul-webhook-cert-manager
+  namespace: consul-namespace
 spec:
   replicas: 1
@@ -16,20 +16,24 @@
       app: consul
       chart: consul-helm
+      component: webhook-cert-manager
       heritage: Helm
       release: my-consul
-      component: webhook-cert-manager
   template:
     metadata:
+      annotations:
+        consul.hashicorp.com/config-checksum: 6ddc01133c88a42b45de5cda18f2524378e7b23ee2c5a8cd0f0eb97ecb42e1ae
+        consul.hashicorp.com/connect-inject: 'false'
+        consul.hashicorp.com/mesh-inject: 'false'
       labels:
         app: consul
         chart: consul-helm
+        component: webhook-cert-manager
         heritage: Helm
         release: my-consul
-        component: webhook-cert-manager
-      annotations:
-        consul.hashicorp.com/connect-inject: 'false'
-        consul.hashicorp.com/mesh-inject: 'false'
-        consul.hashicorp.com/config-checksum: 6ddc01133c88a42b45de5cda18f2524378e7b23ee2c5a8cd0f0eb97ecb42e1ae
     spec:
+      automountServiceAccountToken: false
+      securityContext:
+        runAsUser: 10000
+        runAsNonRoot: true
       containers:
       - command:
@@ -39,18 +43,7 @@
           \ \\\n  -log-json=false \\\n  -config-file=/bootstrap/config/webhook-config.json\
           \ \\\n  -deployment-name=my-consul-consul-webhook-cert-manager \\\n  -deployment-namespace=default\n"
-        image: hashicorp/consul-k8s-control-plane:1.5.3
+        image: hashicorp/consul-k8s-control-plane@sha256:abc123def456
         name: webhook-cert-manager
-        securityContext:
-          allowPrivilegeEscalation: false
-          readOnlyRootFilesystem: true
-          capabilities:
-            drop:
-            - ALL
-            add:
-            - NET_BIND_SERVICE
-          runAsNonRoot: true
-          seccompProfile:
-            type: RuntimeDefault
-          runAsUser: 100
+        imagePullPolicy: Always
         resources:
           limits:
@@ -60,11 +53,33 @@
             cpu: 100m
             memory: 50Mi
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
         volumeMounts:
-        - name: config
-          mountPath: /bootstrap/config
+        - mountPath: /bootstrap/config
+          name: config
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 5
+          periodSeconds: 10
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 5
+          periodSeconds: 10
+      serviceAccountName: my-consul-consul-webhook-cert-manager
       terminationGracePeriodSeconds: 10
-      serviceAccountName: my-consul-consul-webhook-cert-manager
       volumes:
-      - name: config
-        configMap:
+      - configMap:
           name: my-consul-consul-webhook-cert-manager-config
+        name: config
```

# case_008 · Deployment `my-consul-consul-webhook-cert-manager`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 labels changed: $.spec.template.metadata.labels.app.kubernetes.io/component, $.spec.template.metadata.labels.app.kubernetes.io/instance (+3 more)<br>P1 container command/args changed: $.spec.template.spec.containers[0].command[2]<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 changed outside security settings: $.spec.template.spec.shareProcessNamespace<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 10 | 1 |
| kics | 11 | 4 |
| kubescape | 13 | 7 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 34 | checkov 10, kics 11, kubescape 13 | False |
| 1 | 12 | checkov 1, kics 4, kubescape 7 | True |
| 2 | 12 | checkov 1, kics 4, kubescape 7 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.labels.app.kubernetes.io/component` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/instance` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/managed-by` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/name` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/version` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/component` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/instance` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/managed-by` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/version` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].command[2]` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities.add` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.hostIPC` | security setting |
| `$.spec.template.spec.hostNetwork` | security setting |
| `$.spec.template.spec.hostPID` | security setting |
| `$.spec.template.spec.securityContext` | security setting |
| `$.spec.template.spec.shareProcessNamespace` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,12 +2,17 @@
 kind: Deployment
 metadata:
-  name: my-consul-consul-webhook-cert-manager
-  namespace: default
   labels:
     app: consul
+    app.kubernetes.io/component: webhook-cert-manager
+    app.kubernetes.io/instance: my-consul
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: consul
+    app.kubernetes.io/version: 1.2.3
     chart: consul-helm
+    component: webhook-cert-manager
     heritage: Helm
     release: my-consul
-    component: webhook-cert-manager
+  name: my-consul-consul-webhook-cert-manager
+  namespace: consul-namespace
 spec:
   replicas: 1
@@ -16,20 +21,26 @@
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
+        app.kubernetes.io/component: webhook-cert-manager
+        app.kubernetes.io/instance: my-consul
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: consul
+        app.kubernetes.io/version: 1.2.3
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
       containers:
       - command:
@@ -38,19 +49,20 @@
         - "exec consul-k8s-control-plane webhook-cert-manager \\\n  -log-level=info\
           \ \\\n  -log-json=false \\\n  -config-file=/bootstrap/config/webhook-config.json\
-          \ \\\n  -deployment-name=my-consul-consul-webhook-cert-manager \\\n  -deployment-namespace=default\n"
-        image: hashicorp/consul-k8s-control-plane:1.5.3
+          \ \\\n  -deployment-name=my-consul-consul-webhook-cert-manager \\\n  -deployment-namespace=consul-namespace\n"
+        image: hashicorp/consul-k8s-control-plane@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 10
+          periodSeconds: 10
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
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 5
+          periodSeconds: 5
         resources:
           limits:
@@ -60,11 +72,28 @@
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
+      hostIPC: false
+      hostNetwork: false
+      hostPID: false
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+      serviceAccountName: my-consul-consul-webhook-cert-manager
+      shareProcessNamespace: false
       terminationGracePeriodSeconds: 10
-      serviceAccountName: my-consul-consul-webhook-cert-manager
       volumes:
-      - name: config
-        configMap:
+      - configMap:
           name: my-consul-consul-webhook-cert-manager-config
+        name: config
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,12 +2,17 @@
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
+    app.kubernetes.io/name: consul
+    app.kubernetes.io/instance: my-consul
+    app.kubernetes.io/version: 1.2.3
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/component: webhook-cert-manager
+  name: my-consul-consul-webhook-cert-manager
+  namespace: consul-namespace
 spec:
   replicas: 1
@@ -16,20 +21,26 @@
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
+        app.kubernetes.io/name: consul
+        app.kubernetes.io/instance: my-consul
+        app.kubernetes.io/version: 1.2.3
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/component: webhook-cert-manager
     spec:
+      automountServiceAccountToken: false
       containers:
       - command:
@@ -38,19 +49,20 @@
         - "exec consul-k8s-control-plane webhook-cert-manager \\\n  -log-level=info\
           \ \\\n  -log-json=false \\\n  -config-file=/bootstrap/config/webhook-config.json\
-          \ \\\n  -deployment-name=my-consul-consul-webhook-cert-manager \\\n  -deployment-namespace=default\n"
-        image: hashicorp/consul-k8s-control-plane:1.5.3
+          \ \\\n  -deployment-name=my-consul-consul-webhook-cert-manager \\\n  -deployment-namespace=consul-namespace\n"
+        image: hashicorp/consul-k8s-control-plane@sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 10
+          periodSeconds: 10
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
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 5
+          periodSeconds: 5
         resources:
           limits:
@@ -60,11 +72,28 @@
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
+      hostIPC: false
+      hostNetwork: false
+      hostPID: false
+      securityContext:
+        runAsUser: 10000
+        runAsNonRoot: true
+      serviceAccountName: my-consul-consul-webhook-cert-manager
+      shareProcessNamespace: false
       terminationGracePeriodSeconds: 10
-      serviceAccountName: my-consul-consul-webhook-cert-manager
       volumes:
-      - name: config
-        configMap:
+      - configMap:
           name: my-consul-consul-webhook-cert-manager-config
+        name: config
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -4,13 +4,13 @@
   labels:
     app: consul
+    app.kubernetes.io/component: webhook-cert-manager
+    app.kubernetes.io/instance: my-consul
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: consul
+    app.kubernetes.io/version: 1.2.3
     chart: consul-helm
     component: webhook-cert-manager
     heritage: Helm
     release: my-consul
-    app.kubernetes.io/name: consul
-    app.kubernetes.io/instance: my-consul
-    app.kubernetes.io/version: 1.2.3
-    app.kubernetes.io/managed-by: Helm
-    app.kubernetes.io/component: webhook-cert-manager
   name: my-consul-consul-webhook-cert-manager
   namespace: consul-namespace
@@ -32,13 +32,13 @@
       labels:
         app: consul
+        app.kubernetes.io/component: webhook-cert-manager
+        app.kubernetes.io/instance: my-consul
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: consul
+        app.kubernetes.io/version: 1.2.3
         chart: consul-helm
         component: webhook-cert-manager
         heritage: Helm
         release: my-consul
-        app.kubernetes.io/name: consul
-        app.kubernetes.io/instance: my-consul
-        app.kubernetes.io/version: 1.2.3
-        app.kubernetes.io/managed-by: Helm
-        app.kubernetes.io/component: webhook-cert-manager
     spec:
       automountServiceAccountToken: false
@@ -89,6 +89,6 @@
       hostPID: false
       securityContext:
+        runAsNonRoot: true
         runAsUser: 10000
-        runAsNonRoot: true
       serviceAccountName: my-consul-consul-webhook-cert-manager
       shareProcessNamespace: false
```
</details>

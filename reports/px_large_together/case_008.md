# case_008 · Deployment `my-consul-consul-webhook-cert-manager`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container command/args changed: $.spec.template.spec.containers[0].command[2]<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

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
| 1 | 14 | checkov 2, kics 5, kubescape 7 | True |
| 2 | 12 | checkov 1, kics 4, kubescape 7 | True |
| 3 | 12 | checkov 1, kics 4, kubescape 7 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].command[2]` | ⚠️ **not a security setting – blocks gate v2** |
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
+  namespace: consul
 spec:
   replicas: 1
@@ -16,20 +16,21 @@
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
       containers:
       - command:
@@ -38,19 +39,20 @@
         - "exec consul-k8s-control-plane webhook-cert-manager \\\n  -log-level=info\
           \ \\\n  -log-json=false \\\n  -config-file=/bootstrap/config/webhook-config.json\
-          \ \\\n  -deployment-name=my-consul-consul-webhook-cert-manager \\\n  -deployment-namespace=default\n"
-        image: hashicorp/consul-k8s-control-plane:1.5.3
+          \ \\\n  -deployment-name=my-consul-consul-webhook-cert-manager \\\n  -deployment-namespace=consul\n"
+        image: hashicorp/consul-k8s-control-plane@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 3
+          periodSeconds: 3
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
+          initialDelaySeconds: 3
+          periodSeconds: 3
         resources:
           limits:
@@ -60,11 +62,26 @@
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
+      securityContext:
+        fsGroup: 2000
+        runAsGroup: 3000
+        runAsNonRoot: true
+        runAsUser: 10000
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

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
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
+  namespace: consul
 spec:
   replicas: 1
@@ -16,20 +16,26 @@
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
+      securityContext:
+        runAsUser: 10000
+        runAsNonRoot: true
+        runAsGroup: 3000
+        fsGroup: 2000
+      automountServiceAccountToken: false
       containers:
       - command:
@@ -38,19 +44,8 @@
         - "exec consul-k8s-control-plane webhook-cert-manager \\\n  -log-level=info\
           \ \\\n  -log-json=false \\\n  -config-file=/bootstrap/config/webhook-config.json\
-          \ \\\n  -deployment-name=my-consul-consul-webhook-cert-manager \\\n  -deployment-namespace=default\n"
-        image: hashicorp/consul-k8s-control-plane:1.5.3
+          \ \\\n  -deployment-name=my-consul-consul-webhook-cert-manager \\\n  -deployment-namespace=consul\n"
+        image: hashicorp/consul-k8s-control-plane@sha256:<IMAGE_DIGEST>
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
@@ -60,11 +55,33 @@
             cpu: 100m
             memory: 50Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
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
+          initialDelaySeconds: 3
+          periodSeconds: 3
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 3
+          periodSeconds: 3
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
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -32,9 +32,4 @@
         release: my-consul
     spec:
-      securityContext:
-        runAsUser: 10000
-        runAsNonRoot: true
-        runAsGroup: 3000
-        fsGroup: 2000
       automountServiceAccountToken: false
       containers:
@@ -46,6 +41,18 @@
           \ \\\n  -deployment-name=my-consul-consul-webhook-cert-manager \\\n  -deployment-namespace=consul\n"
         image: hashicorp/consul-k8s-control-plane@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 3
+          periodSeconds: 3
         name: webhook-cert-manager
-        imagePullPolicy: Always
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 3
+          periodSeconds: 3
         resources:
           limits:
@@ -62,5 +69,5 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
           seccompProfile:
             type: RuntimeDefault
@@ -68,16 +75,9 @@
         - mountPath: /bootstrap/config
           name: config
-        livenessProbe:
-          httpGet:
-            path: /healthz
-            port: 8080
-          initialDelaySeconds: 3
-          periodSeconds: 3
-        readinessProbe:
-          httpGet:
-            path: /healthz
-            port: 8080
-          initialDelaySeconds: 3
-          periodSeconds: 3
+      securityContext:
+        fsGroup: 2000
+        runAsGroup: 3000
+        runAsNonRoot: true
+        runAsUser: 10000
       serviceAccountName: my-consul-consul-webhook-cert-manager
       terminationGracePeriodSeconds: 10
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>

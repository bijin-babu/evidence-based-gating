# case_011 · Deployment `my-consul-consul-connect-injector`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container command/args changed: $.spec.template.spec.containers[0].command[2]<br>P1 environment variables changed/removed: $.spec.template.spec.containers[0].env[2].value<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].command[2]` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[2].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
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
-  name: my-consul-consul-connect-injector
-  namespace: default
   labels:
     app: consul
     chart: consul-helm
+    component: connect-injector
     heritage: Helm
     release: my-consul
-    component: connect-injector
+  name: my-consul-consul-connect-injector
+  namespace: non-default
 spec:
   replicas: 1
@@ -16,65 +16,32 @@
       app: consul
       chart: consul-helm
+      component: connect-injector
       release: my-consul
-      component: connect-injector
   template:
     metadata:
+      annotations:
+        consul.hashicorp.com/connect-inject: 'false'
+        consul.hashicorp.com/mesh-inject: 'false'
       labels:
         app: consul
         chart: consul-helm
+        component: connect-injector
         release: my-consul
-        component: connect-injector
-      annotations:
-        consul.hashicorp.com/connect-inject: 'false'
-        consul.hashicorp.com/mesh-inject: 'false'
     spec:
-      serviceAccountName: my-consul-consul-connect-injector
+      securityContext:
+        runAsUser: 10000
+        runAsNonRoot: true
+        runAsGroup: 10000
+        fsGroup: 10000
       containers:
-      - name: sidecar-injector
-        image: hashicorp/consul-k8s-control-plane:1.5.3
-        ports:
-        - containerPort: 8080
-          name: webhook-server
-          protocol: TCP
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
-        env:
-        - name: NAMESPACE
-          valueFrom:
-            fieldRef:
-              fieldPath: metadata.namespace
-        - name: POD_NAME
-          valueFrom:
-            fieldRef:
-              fieldPath: metadata.name
-        - name: CONSUL_ADDRESSES
-          value: my-consul-consul-server.default.svc
-        - name: CONSUL_GRPC_PORT
-          value: '8502'
-        - name: CONSUL_HTTP_PORT
-          value: '8500'
-        - name: CONSUL_DATACENTER
-          value: dc1
-        - name: CONSUL_API_TIMEOUT
-          value: 5s
-        command:
+      - command:
         - /bin/sh
         - -ec
         - "exec consul-k8s-control-plane inject-connect \\\n  -log-level=info \\\n\
-          \  -log-json=false \\\n  -default-inject=false \\\n  -consul-image=\"hashicorp/consul:1.19.2\"\
-          \ \\\n  -consul-dataplane-image=\"hashicorp/consul-dataplane:1.5.3\" \\\n\
-          \  -consul-k8s-image=\"hashicorp/consul-k8s-control-plane:1.5.3\" \\\n \
-          \ -release-name=\"my-consul\" \\\n  -release-namespace=\"default\" \\\n\
-          \  -resource-prefix=my-consul-consul \\\n  -listen=:8080 \\\n  -default-enable-transparent-proxy=true\
+          \  -log-json=false \\\n  -default-inject=false \\\n  -consul-image=\"hashicorp/consul:1.19.2@sha256:<digest>\"\
+          \ \\\n  -consul-dataplane-image=\"hashicorp/consul-dataplane:1.5.3@sha256:<digest>\"\
+          \ \\\n  -consul-k8s-image=\"hashicorp/consul-k8s-control-plane:1.5.3@sha256:<digest>\"\
+          \ \\\n  -release-name=\"my-consul\" \\\n  -release-namespace=\"non-default\"\
+          \ \\\n  -resource-prefix=my-consul-consul \\\n  -listen=:8080 \\\n  -default-enable-transparent-proxy=true\
           \ \\\n  -enable-cni=false \\\n  -transparent-proxy-default-overwrite-probes=true\
           \ \\\n  -enable-consul-dns=true \\\n  -default-enable-metrics=false \\\n\
@@ -92,35 +59,48 @@
           \ \\\n  -init-container-memory-request=25Mi \\\n  -init-container-cpu-request=50m\
           \ \\\n  -enable-telemetry-collector=false  \\\n"
-        startupProbe:
+        env:
+        - name: NAMESPACE
+          valueFrom:
+            fieldRef:
+              fieldPath: metadata.namespace
+        - name: POD_NAME
+          valueFrom:
+            fieldRef:
+              fieldPath: metadata.name
+        - name: CONSUL_ADDRESSES
+          value: my-consul-consul-server.non-default.svc
+        - name: CONSUL_GRPC_PORT
+          value: '8502'
+        - name: CONSUL_HTTP_PORT
+          value: '8500'
+        - name: CONSUL_DATACENTER
+          value: dc1
+        - name: CONSUL_API_TIMEOUT
+          value: 5s
+        image: hashicorp/consul-k8s-control-plane:1.5.3@sha256:<digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          failureThreshold: 2
           httpGet:
             path: /readyz/ready
             port: 9445
             scheme: HTTP
-          initialDelaySeconds: 30
-          failureThreshold: 15
-          periodSeconds: 2
+          initialDelaySeconds: 1
+          successThreshold: 1
           timeoutSeconds: 5
-        livenessProbe:
+        name: sidecar-injector
+        ports:
+        - containerPort: 8080
+          name: webhook-server
+          protocol: TCP
+        readinessProbe:
+          failureThreshold: 2
           httpGet:
             path: /readyz/ready
             port: 9445
             scheme: HTTP
-          failureThreshold: 2
-          initialDelaySeconds: 1
-          successThreshold: 1
-          timeoutSeconds: 5
-        readinessProbe:
-          httpGet:
-            path: /readyz/ready
-            port: 9445
-            scheme: HTTP
-          failureThreshold: 2
           initialDelaySeconds: 2
           successThreshold: 1
           timeoutSeconds: 5
-        volumeMounts:
-        - name: certs
-          mountPath: /etc/connect-injector/certs
-          readOnly: true
         resources:
           limits:
@@ -130,4 +110,29 @@
             cpu: 50m
             memory: 200Mi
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
+        startupProbe:
+          failureThreshold: 15
+          httpGet:
+            path: /readyz/ready
+            port: 9445
+            scheme: HTTP
+          initialDelaySeconds: 30
+          periodSeconds: 2
+          timeoutSeconds: 5
+        volumeMounts:
+        - mountPath: /etc/connect-injector/certs
+          name: certs
+          readOnly: true
+      serviceAccountName: my-consul-consul-connect-injector
+      automountServiceAccountToken: false
       volumes:
       - name: certs
```

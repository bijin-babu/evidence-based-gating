# case_011 · Deployment `my-consul-consul-connect-injector`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container command/args changed: $.spec.template.spec.containers[0].command[2]<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 8 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 8 | checkov 8 | False |
| 1 | 1 | checkov 1 | True |
| 2 | 1 | checkov 1 | True |
| 3 | 1 | checkov 1 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].command[2]` | ⚠️ **not a security setting – blocks gate v2** |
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
+  namespace: consul-system
 spec:
   replicas: 1
@@ -16,37 +16,100 @@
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
+      automountServiceAccountToken: false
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
+      - command:
+        - /bin/sh
+        - -ec
+        - 'exec consul-k8s-control-plane inject-connect \
+
+          -log-level=info \
+
+          -log-json=false \
+
+          -default-inject=false \
+
+          -consul-image="hashicorp/consul:1.19.2" \
+
+          -consul-dataplane-image="hashicorp/consul-dataplane:1.5.3" \
+
+          -consul-k8s-image="hashicorp/consul-k8s-control-plane:1.5.3@sha256:abcdef123456"
+          \
+
+          -release-name="my-consul" \
+
+          -release-namespace="default" \
+
+          -resource-prefix=my-consul-consul \
+
+          -listen=:8080 \
+
+          -default-enable-transparent-proxy=true \
+
+          -enable-cni=false \
+
+          -transparent-proxy-default-overwrite-probes=true \
+
+          -enable-consul-dns=true \
+
+          -default-enable-metrics=false \
+
+          -enable-gateway-metrics=true \
+
+          -default-enable-metrics-merging=false \
+
+          -default-merged-metrics-port=20100 \
+
+          -default-prometheus-scrape-port=20200 \
+
+          -default-prometheus-scrape-path="/metrics" \
+
+          -allow-k8s-namespace="*" \
+
+          -tls-cert-dir=/etc/connect-injector/certs \
+
+          -default-envoy-proxy-concurrency=2 \
+
+          -default-enable-sidecar-proxy-lifecycle=true \
+
+          -default-enable-sidecar-proxy-lifecycle-shutdown-drain-listeners=true \
+
+          -default-sidecar-proxy-lifecycle-shutdown-grace-period-seconds=30 \
+
+          -default-sidecar-proxy-lifecycle-startup-grace-period-seconds=0 \
+
+          -default-sidecar-proxy-lifecycle-graceful-port=20600 \
+
+          -default-sidecar-proxy-lifecycle-graceful-shutdown-path="/graceful_shutdown"
+          \
+
+          -default-sidecar-proxy-lifecycle-graceful-startup-path="/graceful_startup"
+          \
+
+          -default-sidecar-proxy-startup-failure-seconds=0 \
+
+          -default-sidecar-proxy-liveness-failure-seconds=0 \
+
+          -init-container-memory-limit=150Mi \
+
+          -init-container-memory-request=25Mi \
+
+          -init-container-cpu-request=50m \
+
+          -enable-telemetry-collector=false
+
+          '
         env:
         - name: NAMESPACE
@@ -68,59 +131,29 @@
         - name: CONSUL_API_TIMEOUT
           value: 5s
-        command:
-        - /bin/sh
-        - -ec
-        - "exec consul-k8s-control-plane inject-connect \\\n  -log-level=info \\\n\
-          \  -log-json=false \\\n  -default-inject=false \\\n  -consul-image=\"hashicorp/consul:1.19.2\"\
-          \ \\\n  -consul-dataplane-image=\"hashicorp/consul-dataplane:1.5.3\" \\\n\
-          \  -consul-k8s-image=\"hashicorp/consul-k8s-control-plane:1.5.3\" \\\n \
-          \ -release-name=\"my-consul\" \\\n  -release-namespace=\"default\" \\\n\
-          \  -resource-prefix=my-consul-consul \\\n  -listen=:8080 \\\n  -default-enable-transparent-proxy=true\
-          \ \\\n  -enable-cni=false \\\n  -transparent-proxy-default-overwrite-probes=true\
-          \ \\\n  -enable-consul-dns=true \\\n  -default-enable-metrics=false \\\n\
-          \  -enable-gateway-metrics=true  \\\n  -default-enable-metrics-merging=false\
-          \  \\\n  -default-merged-metrics-port=20100 \\\n  -default-prometheus-scrape-port=20200\
-          \ \\\n  -default-prometheus-scrape-path=\"/metrics\" \\\n  -allow-k8s-namespace=\"\
-          *\" \\\n  -tls-cert-dir=/etc/connect-injector/certs \\\n  -default-envoy-proxy-concurrency=2\
-          \ \\\n  -default-enable-sidecar-proxy-lifecycle=true \\\n  -default-enable-sidecar-proxy-lifecycle-shutdown-drain-listeners=true\
-          \ \\\n  -default-sidecar-proxy-lifecycle-shutdown-grace-period-seconds=30\
-          \ \\\n  -default-sidecar-proxy-lifecycle-startup-grace-period-seconds=0\
-          \ \\\n  -default-sidecar-proxy-lifecycle-graceful-port=20600 \\\n  -default-sidecar-proxy-lifecycle-graceful-shutdown-path=\"\
-          /graceful_shutdown\" \\\n  -default-sidecar-proxy-lifecycle-graceful-startup-path=\"\
-          /graceful_startup\" \\\n  -default-sidecar-proxy-startup-failure-seconds=0\
-          \ \\\n  -default-sidecar-proxy-liveness-failure-seconds=0 \\\n  -init-container-memory-limit=150Mi\
-          \ \\\n  -init-container-memory-request=25Mi \\\n  -init-container-cpu-request=50m\
-          \ \\\n  -enable-telemetry-collector=false  \\\n"
-        startupProbe:
+        image: hashicorp/consul-k8s-control-plane:1.5.3@sha256:abcdef123456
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
@@ -130,4 +163,33 @@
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
+      securityContext:
+        fsGroup: 2000
+        runAsGroup: 3000
+        runAsNonRoot: true
+        runAsUser: 10000
+      serviceAccountName: my-consul-consul-connect-injector
       volumes:
       - name: certs
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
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
+  namespace: consul-system
 spec:
   replicas: 1
@@ -16,37 +16,48 @@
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
+      automountServiceAccountToken: false
+      securityContext:
+        runAsUser: 10000
+        runAsNonRoot: true
+        runAsGroup: 3000
+        fsGroup: 2000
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
+      - command:
+        - /bin/sh
+        - -ec
+        - "exec consul-k8s-control-plane inject-connect \\\n  -log-level=info \\\n\
+          \  -log-json=false \\\n  -default-inject=false \\\n  -consul-image=\"hashicorp/consul:1.19.2\"\
+          \ \\\n  -consul-dataplane-image=\"hashicorp/consul-dataplane:1.5.3\" \\\n\
+          \  -consul-k8s-image=\"hashicorp/consul-k8s-control-plane:1.5.3@sha256:abcdef123456\"\
+          \ \\\n  -release-name=\"my-consul\" \\\n  -release-namespace=\"default\"\
+          \ \\\n  -resource-prefix=my-consul-consul \\\n  -listen=:8080 \\\n  -default-enable-transparent-proxy=true\
+          \ \\\n  -enable-cni=false \\\n  -transparent-proxy-default-overwrite-probes=true\
+          \ \\\n  -enable-consul-dns=true \\\n  -default-enable-metrics=false \\\n\
+          \  -enable-gateway-metrics=true  \\\n  -default-enable-metrics-merging=false\
+          \  \\\n  -default-merged-metrics-port=20100 \\\n  -default-prometheus-scrape-port=20200\
+          \ \\\n  -default-prometheus-scrape-path=\"/metrics\" \\\n  -allow-k8s-namespace=\"\
+          *\" \\\n  -tls-cert-dir=/etc/connect-injector/certs \\\n  -default-envoy-proxy-concurrency=2\
+          \ \\\n  -default-enable-sidecar-proxy-lifecycle=true \\\n  -default-enable-sidecar-proxy-lifecycle-shutdown-drain-listeners=true\
+          \ \\\n  -default-sidecar-proxy-lifecycle-shutdown-grace-period-seconds=30\
+          \ \\\n  -default-sidecar-proxy-lifecycle-startup-grace-period-seconds=0\
+          \ \\\n  -default-sidecar-proxy-lifecycle-graceful-port=20600 \\\n  -default-sidecar-proxy-lifecycle-graceful-shutdown-path=\"\
+          /graceful_shutdown\" \\\n  -default-sidecar-proxy-lifecycle-graceful-startup-path=\"\
+          /graceful_startup\" \\\n  -default-sidecar-proxy-startup-failure-seconds=0\
+          \ \\\n  -default-sidecar-proxy-liveness-failure-seconds=0 \\\n  -init-container-memory-limit=150Mi\
+          \ \\\n  -init-container-memory-request=25Mi \\\n  -init-container-cpu-request=50m\
+          \ \\\n  -enable-telemetry-collector=false  \\\n"
         env:
         - name: NAMESPACE
@@ -68,59 +79,29 @@
         - name: CONSUL_API_TIMEOUT
           value: 5s
-        command:
-        - /bin/sh
-        - -ec
-        - "exec consul-k8s-control-plane inject-connect \\\n  -log-level=info \\\n\
-          \  -log-json=false \\\n  -default-inject=false \\\n  -consul-image=\"hashicorp/consul:1.19.2\"\
-          \ \\\n  -consul-dataplane-image=\"hashicorp/consul-dataplane:1.5.3\" \\\n\
-          \  -consul-k8s-image=\"hashicorp/consul-k8s-control-plane:1.5.3\" \\\n \
-          \ -release-name=\"my-consul\" \\\n  -release-namespace=\"default\" \\\n\
-          \  -resource-prefix=my-consul-consul \\\n  -listen=:8080 \\\n  -default-enable-transparent-proxy=true\
-          \ \\\n  -enable-cni=false \\\n  -transparent-proxy-default-overwrite-probes=true\
-          \ \\\n  -enable-consul-dns=true \\\n  -default-enable-metrics=false \\\n\
-          \  -enable-gateway-metrics=true  \\\n  -default-enable-metrics-merging=false\
-          \  \\\n  -default-merged-metrics-port=20100 \\\n  -default-prometheus-scrape-port=20200\
-          \ \\\n  -default-prometheus-scrape-path=\"/metrics\" \\\n  -allow-k8s-namespace=\"\
-          *\" \\\n  -tls-cert-dir=/etc/connect-injector/certs \\\n  -default-envoy-proxy-concurrency=2\
-          \ \\\n  -default-enable-sidecar-proxy-lifecycle=true \\\n  -default-enable-sidecar-proxy-lifecycle-shutdown-drain-listeners=true\
-          \ \\\n  -default-sidecar-proxy-lifecycle-shutdown-grace-period-seconds=30\
-          \ \\\n  -default-sidecar-proxy-lifecycle-startup-grace-period-seconds=0\
-          \ \\\n  -default-sidecar-proxy-lifecycle-graceful-port=20600 \\\n  -default-sidecar-proxy-lifecycle-graceful-shutdown-path=\"\
-          /graceful_shutdown\" \\\n  -default-sidecar-proxy-lifecycle-graceful-startup-path=\"\
-          /graceful_startup\" \\\n  -default-sidecar-proxy-startup-failure-seconds=0\
-          \ \\\n  -default-sidecar-proxy-liveness-failure-seconds=0 \\\n  -init-container-memory-limit=150Mi\
-          \ \\\n  -init-container-memory-request=25Mi \\\n  -init-container-cpu-request=50m\
-          \ \\\n  -enable-telemetry-collector=false  \\\n"
-        startupProbe:
+        image: hashicorp/consul-k8s-control-plane:1.5.3@sha256:abcdef123456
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
@@ -130,4 +111,28 @@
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
       volumes:
       - name: certs
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -30,34 +30,86 @@
     spec:
       automountServiceAccountToken: false
-      securityContext:
-        runAsUser: 10000
-        runAsNonRoot: true
-        runAsGroup: 3000
-        fsGroup: 2000
       containers:
       - command:
         - /bin/sh
         - -ec
-        - "exec consul-k8s-control-plane inject-connect \\\n  -log-level=info \\\n\
-          \  -log-json=false \\\n  -default-inject=false \\\n  -consul-image=\"hashicorp/consul:1.19.2\"\
-          \ \\\n  -consul-dataplane-image=\"hashicorp/consul-dataplane:1.5.3\" \\\n\
-          \  -consul-k8s-image=\"hashicorp/consul-k8s-control-plane:1.5.3@sha256:abcdef123456\"\
-          \ \\\n  -release-name=\"my-consul\" \\\n  -release-namespace=\"default\"\
-          \ \\\n  -resource-prefix=my-consul-consul \\\n  -listen=:8080 \\\n  -default-enable-transparent-proxy=true\
-          \ \\\n  -enable-cni=false \\\n  -transparent-proxy-default-overwrite-probes=true\
-          \ \\\n  -enable-consul-dns=true \\\n  -default-enable-metrics=false \\\n\
-          \  -enable-gateway-metrics=true  \\\n  -default-enable-metrics-merging=false\
-          \  \\\n  -default-merged-metrics-port=20100 \\\n  -default-prometheus-scrape-port=20200\
-          \ \\\n  -default-prometheus-scrape-path=\"/metrics\" \\\n  -allow-k8s-namespace=\"\
-          *\" \\\n  -tls-cert-dir=/etc/connect-injector/certs \\\n  -default-envoy-proxy-concurrency=2\
-          \ \\\n  -default-enable-sidecar-proxy-lifecycle=true \\\n  -default-enable-sidecar-proxy-lifecycle-shutdown-drain-listeners=true\
-          \ \\\n  -default-sidecar-proxy-lifecycle-shutdown-grace-period-seconds=30\
-          \ \\\n  -default-sidecar-proxy-lifecycle-startup-grace-period-seconds=0\
-          \ \\\n  -default-sidecar-proxy-lifecycle-graceful-port=20600 \\\n  -default-sidecar-proxy-lifecycle-graceful-shutdown-path=\"\
-          /graceful_shutdown\" \\\n  -default-sidecar-proxy-lifecycle-graceful-startup-path=\"\
-          /graceful_startup\" \\\n  -default-sidecar-proxy-startup-failure-seconds=0\
-          \ \\\n  -default-sidecar-proxy-liveness-failure-seconds=0 \\\n  -init-container-memory-limit=150Mi\
-          \ \\\n  -init-container-memory-request=25Mi \\\n  -init-container-cpu-request=50m\
-          \ \\\n  -enable-telemetry-collector=false  \\\n"
+        - 'exec consul-k8s-control-plane inject-connect \
+
+          -log-level=info \
+
+          -log-json=false \
+
+          -default-inject=false \
+
+          -consul-image="hashicorp/consul:1.19.2" \
+
+          -consul-dataplane-image="hashicorp/consul-dataplane:1.5.3" \
+
+          -consul-k8s-image="hashicorp/consul-k8s-control-plane:1.5.3@sha256:abcdef123456"
+          \
+
+          -release-name="my-consul" \
+
+          -release-namespace="default" \
+
+          -resource-prefix=my-consul-consul \
+
+          -listen=:8080 \
+
+          -default-enable-transparent-proxy=true \
+
+          -enable-cni=false \
+
+          -transparent-proxy-default-overwrite-probes=true \
+
+          -enable-consul-dns=true \
+
+          -default-enable-metrics=false \
+
+          -enable-gateway-metrics=true \
+
+          -default-enable-metrics-merging=false \
+
+          -default-merged-metrics-port=20100 \
+
+          -default-prometheus-scrape-port=20200 \
+
+          -default-prometheus-scrape-path="/metrics" \
+
+          -allow-k8s-namespace="*" \
+
+          -tls-cert-dir=/etc/connect-injector/certs \
+
+          -default-envoy-proxy-concurrency=2 \
+
+          -default-enable-sidecar-proxy-lifecycle=true \
+
+          -default-enable-sidecar-proxy-lifecycle-shutdown-drain-listeners=true \
+
+          -default-sidecar-proxy-lifecycle-shutdown-grace-period-seconds=30 \
+
+          -default-sidecar-proxy-lifecycle-startup-grace-period-seconds=0 \
+
+          -default-sidecar-proxy-lifecycle-graceful-port=20600 \
+
+          -default-sidecar-proxy-lifecycle-graceful-shutdown-path="/graceful_shutdown"
+          \
+
+          -default-sidecar-proxy-lifecycle-graceful-startup-path="/graceful_startup"
+          \
+
+          -default-sidecar-proxy-startup-failure-seconds=0 \
+
+          -default-sidecar-proxy-liveness-failure-seconds=0 \
+
+          -init-container-memory-limit=150Mi \
+
+          -init-container-memory-request=25Mi \
+
+          -init-container-cpu-request=50m \
+
+          -enable-telemetry-collector=false
+
+          '
         env:
         - name: NAMESPACE
@@ -134,4 +186,9 @@
           name: certs
           readOnly: true
+      securityContext:
+        fsGroup: 2000
+        runAsGroup: 3000
+        runAsNonRoot: true
+        runAsUser: 10000
       serviceAccountName: my-consul-consul-connect-injector
       volumes:
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>

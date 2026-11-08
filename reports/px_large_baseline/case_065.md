# case_065 · Deployment `istio-sidecar-injector`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 changed outside security settings: $.apiVersion<br>P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## What changed

| Path | Type |
|---|---|
| `$.apiVersion` | ⚠️ **not a security setting – blocks gate v2** |
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests.memory` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -1,30 +1,66 @@
-apiVersion: extensions/v1beta1
+apiVersion: apps/v1
 kind: Deployment
 metadata:
-  name: istio-sidecar-injector
-  namespace: default
   labels:
     app: sidecarInjectorWebhook
+    chart: sidecarInjectorWebhook-1.1.0
+    heritage: Helm
     istio: sidecar-injector
-    chart: sidecarInjectorWebhook-1.1.0
     release: my-istio
     version: 1.1.0
-    heritage: Helm
+  name: istio-sidecar-injector
+  namespace: istio-system
 spec:
   replicas: 1
   template:
     metadata:
+      annotations:
+        scheduler.alpha.kubernetes.io/critical-pod: ''
+        sidecar.istio.io/inject: 'false'
+        seccomp.security.alpha.kubernetes.io/pod: docker/default
       labels:
         istio: sidecar-injector
-      annotations:
-        sidecar.istio.io/inject: 'false'
-        scheduler.alpha.kubernetes.io/critical-pod: ''
     spec:
-      serviceAccountName: istio-sidecar-injector-service-account
+      automountServiceAccountToken: false
+      securityContext:
+        runAsUser: 10000
+        runAsNonRoot: true
+        seccompProfile:
+          type: RuntimeDefault
+      affinity:
+        nodeAffinity:
+          preferredDuringSchedulingIgnoredDuringExecution:
+          - preference:
+              matchExpressions:
+              - key: beta.kubernetes.io/arch
+                operator: In
+                values:
+                - amd64
+            weight: 2
+          - preference:
+              matchExpressions:
+              - key: beta.kubernetes.io/arch
+                operator: In
+                values:
+                - ppc64le
+            weight: 2
+          - preference:
+              matchExpressions:
+              - key: beta.kubernetes.io/arch
+                operator: In
+                values:
+                - s390x
+            weight: 2
+          requiredDuringSchedulingIgnoredDuringExecution:
+            nodeSelectorTerms:
+            - matchExpressions:
+              - key: beta.kubernetes.io/arch
+                operator: In
+                values:
+                - amd64
+                - ppc64le
+                - s390x
       containers:
-      - name: sidecar-injector-webhook
-        image: gcr.io/istio-release/sidecar_injector:release-1.0-latest-daily
-        imagePullPolicy: IfNotPresent
-        args:
+      - args:
         - --caCertFile=/etc/istio/certs/root-cert.pem
         - --tlsCertFile=/etc/istio/certs/cert-chain.pem
@@ -34,14 +70,6 @@
         - --healthCheckInterval=2s
         - --healthCheckFile=/health
-        volumeMounts:
-        - name: config-volume
-          mountPath: /etc/istio/config
-          readOnly: true
-        - name: certs
-          mountPath: /etc/istio/certs
-          readOnly: true
-        - name: inject-config
-          mountPath: /etc/istio/inject
-          readOnly: true
+        image: gcr.io/istio-release/sidecar_injector@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
         livenessProbe:
           exec:
@@ -53,4 +81,5 @@
           initialDelaySeconds: 4
           periodSeconds: 4
+        name: sidecar-injector-webhook
         readinessProbe:
           exec:
@@ -65,48 +94,36 @@
           requests:
             cpu: 10m
+            memory: 100Mi
+          limits:
+            cpu: 100m
+            memory: 200Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          readOnlyRootFilesystem: true
+          capabilities:
+            drop:
+            - ALL
+        volumeMounts:
+        - mountPath: /etc/istio/config
+          name: config-volume
+          readOnly: true
+        - mountPath: /etc/istio/certs
+          name: certs
+          readOnly: true
+        - mountPath: /etc/istio/inject
+          name: inject-config
+          readOnly: true
+      serviceAccountName: istio-sidecar-injector-service-account
       volumes:
-      - name: config-volume
-        configMap:
+      - configMap:
           name: istio
+        name: config-volume
       - name: certs
         secret:
           secretName: istio.istio-sidecar-injector-service-account
-      - name: inject-config
-        configMap:
-          name: istio-sidecar-injector
+      - configMap:
           items:
           - key: config
             path: config
-      affinity:
-        nodeAffinity:
-          requiredDuringSchedulingIgnoredDuringExecution:
-            nodeSelectorTerms:
-            - matchExpressions:
-              - key: beta.kubernetes.io/arch
-                operator: In
-                values:
-                - amd64
-                - ppc64le
-                - s390x
-          preferredDuringSchedulingIgnoredDuringExecution:
-          - weight: 2
-            preference:
-              matchExpressions:
-              - key: beta.kubernetes.io/arch
-                operator: In
-                values:
-                - amd64
-          - weight: 2
-            preference:
-              matchExpressions:
-              - key: beta.kubernetes.io/arch
-                operator: In
-                values:
-                - ppc64le
-          - weight: 2
-            preference:
-              matchExpressions:
-              - key: beta.kubernetes.io/arch
-                operator: In
-                values:
-                - s390x
+          name: istio-sidecar-injector
+        name: inject-config
```

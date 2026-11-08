# case_072 · Deployment `my-vertical-pod-autoscaler-admission-controller`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsGroup` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,39 +2,33 @@
 kind: Deployment
 metadata:
+  labels:
+    app.kubernetes.io/component: admission-controller
+    app.kubernetes.io/instance: my-vertical-pod-autoscaler
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: vertical-pod-autoscaler
+    app.kubernetes.io/version: 1.2.1
+    helm.sh/chart: vertical-pod-autoscaler-9.9.0
   name: my-vertical-pod-autoscaler-admission-controller
-  labels:
-    helm.sh/chart: vertical-pod-autoscaler-9.9.0
-    app.kubernetes.io/name: vertical-pod-autoscaler
-    app.kubernetes.io/instance: my-vertical-pod-autoscaler
-    app.kubernetes.io/version: 1.2.1
-    app.kubernetes.io/managed-by: Helm
-    app.kubernetes.io/component: admission-controller
+  namespace: my-namespace
 spec:
   replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/component: admission-controller
+      app.kubernetes.io/instance: my-vertical-pod-autoscaler
       app.kubernetes.io/name: vertical-pod-autoscaler
-      app.kubernetes.io/instance: my-vertical-pod-autoscaler
-      app.kubernetes.io/component: admission-controller
   template:
     metadata:
-      labels:
-        app.kubernetes.io/name: vertical-pod-autoscaler
-        app.kubernetes.io/instance: my-vertical-pod-autoscaler
-        app.kubernetes.io/component: admission-controller
       annotations:
         checksum/tls-secret: ca9725211c8441f3586abcb415d562db4bcd9425d08d73e47dde8c0b05eaeb46
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
+      labels:
+        app.kubernetes.io/component: admission-controller
+        app.kubernetes.io/instance: my-vertical-pod-autoscaler
+        app.kubernetes.io/name: vertical-pod-autoscaler
     spec:
-      serviceAccountName: my-vertical-pod-autoscaler-admission-controller
-      securityContext:
-        runAsGroup: 65534
-        runAsNonRoot: true
-        runAsUser: 65534
+      automountServiceAccountToken: false
       containers:
-      - name: admission-controller
-        securityContext: {}
-        image: registry.k8s.io/autoscaling/vpa-admission-controller:1.2.1
-        imagePullPolicy: IfNotPresent
-        args:
+      - args:
         - --address=:8944
         - --port=8000
@@ -46,12 +40,8 @@
         - name: NAMESPACE
           value: default
-        ports:
-        - name: https
-          containerPort: 8000
-          protocol: TCP
-        - name: http-metrics
-          containerPort: 8944
-          protocol: TCP
+        image: registry.k8s.io/autoscaling/vpa-admission-controller@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
         livenessProbe:
+          failureThreshold: 3
           httpGet:
             path: /health-check
@@ -59,8 +49,16 @@
           initialDelaySeconds: 0
           periodSeconds: 10
+          successThreshold: 1
           timeoutSeconds: 1
+        name: admission-controller
+        ports:
+        - containerPort: 8000
+          name: https
+          protocol: TCP
+        - containerPort: 8944
+          name: http-metrics
+          protocol: TCP
+        readinessProbe:
           failureThreshold: 3
-          successThreshold: 1
-        readinessProbe:
           httpGet:
             path: /health-check
@@ -68,12 +66,28 @@
           initialDelaySeconds: 0
           periodSeconds: 10
+          successThreshold: 1
           timeoutSeconds: 1
-          failureThreshold: 3
-          successThreshold: 1
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          readOnlyRootFilesystem: true
+          runAsGroup: 65534
+          runAsNonRoot: true
+          runAsUser: 65534
+          capabilities:
+            drop:
+            - ALL
         volumeMounts:
-        - name: tls-secret
-          mountPath: /tls-secret
+        - mountPath: /tls-secret
+          name: tls-secret
           readOnly: true
+      securityContext:
+        runAsGroup: 65534
+        runAsNonRoot: true
+        runAsUser: 65534
+      serviceAccountName: my-vertical-pod-autoscaler-admission-controller
       volumes:
       - name: tls-secret
```

# case_048 · Deployment `my-jaeger-operator`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 changed outside security settings: $.spec.template.metadata.name<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,38 +2,28 @@
 kind: Deployment
 metadata:
+  labels:
+    app.kubernetes.io/instance: my-jaeger-operator
+    app.kubernetes.io/name: jaeger-operator
   name: my-jaeger-operator
-  namespace: default
-  labels:
-    app.kubernetes.io/name: jaeger-operator
-    app.kubernetes.io/instance: my-jaeger-operator
+  namespace: jaeger-namespace
 spec:
   replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-jaeger-operator
       app.kubernetes.io/name: jaeger-operator
-      app.kubernetes.io/instance: my-jaeger-operator
   template:
     metadata:
-      name: my-jaeger-operator
       labels:
+        app.kubernetes.io/instance: my-jaeger-operator
         app.kubernetes.io/name: jaeger-operator
-        app.kubernetes.io/instance: my-jaeger-operator
     spec:
-      serviceAccountName: my-jaeger-operator
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 1000
+        seccompProfile:
+          type: RuntimeDefault
       containers:
-      - name: my-jaeger-operator
-        image: jaegertracing/jaeger-operator:1.57.0
-        imagePullPolicy: IfNotPresent
-        ports:
-        - containerPort: 8383
-          name: metrics
-        - containerPort: 9443
-          name: webhook-server
-          protocol: TCP
-        volumeMounts:
-        - mountPath: /tmp/k8s-webhook-server/serving-certs
-          name: cert
-          readOnly: true
-        args:
+      - args:
         - start
         - --metrics-port=8383
@@ -54,5 +44,43 @@
         - name: OPERATOR_NAME
           value: my-jaeger-operator
-        resources: {}
+        image: jaegertracing/jaeger-operator@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        name: my-jaeger-operator
+        ports:
+        - containerPort: 8383
+          name: metrics
+        - containerPort: 9443
+          name: webhook-server
+          protocol: TCP
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
+        volumeMounts:
+        - mountPath: /tmp/k8s-webhook-server/serving-certs
+          name: cert
+          readOnly: true
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8383
+          initialDelaySeconds: 3
+          periodSeconds: 3
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8383
+          initialDelaySeconds: 3
+          periodSeconds: 3
+      serviceAccountName: my-jaeger-operator
+      automountServiceAccountToken: false
       volumes:
       - name: cert
```

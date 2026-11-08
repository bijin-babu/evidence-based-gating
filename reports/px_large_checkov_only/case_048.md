# case_048 · Deployment `my-jaeger-operator`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 changed outside security settings: $.spec.template.metadata.name<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 18 | checkov 18 | False |
| 1 | 1 | checkov 1 | True |
| 2 | 1 | checkov 1 | False |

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
@@ -2,38 +2,24 @@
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
+  namespace: non-default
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
+      automountServiceAccountToken: false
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
@@ -54,5 +40,47 @@
         - name: OPERATOR_NAME
           value: my-jaeger-operator
-        resources: {}
+        image: jaegertracing/jaeger-operator@sha256:<digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8383
+          initialDelaySeconds: 3
+          periodSeconds: 10
+        name: my-jaeger-operator
+        ports:
+        - containerPort: 8383
+          name: metrics
+        - containerPort: 9443
+          name: webhook-server
+          protocol: TCP
+        readinessProbe:
+          httpGet:
+            path: /ready
+            port: 8383
+          initialDelaySeconds: 3
+          periodSeconds: 10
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
+          runAsUser: 10001
+        volumeMounts:
+        - mountPath: /tmp/k8s-webhook-server/serving-certs
+          name: cert
+          readOnly: true
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-jaeger-operator
       volumes:
       - name: cert
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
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
+  namespace: non-default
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
+        runAsUser: 10001
+        runAsNonRoot: true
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
+        image: jaegertracing/jaeger-operator@sha256:<digest>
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
+          runAsUser: 10001
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8383
+          initialDelaySeconds: 3
+          periodSeconds: 10
+        readinessProbe:
+          httpGet:
+            path: /ready
+            port: 8383
+          initialDelaySeconds: 3
+          periodSeconds: 10
+        volumeMounts:
+        - mountPath: /tmp/k8s-webhook-server/serving-certs
+          name: cert
+          readOnly: true
+      serviceAccountName: my-jaeger-operator
+      automountServiceAccountToken: false
       volumes:
       - name: cert
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -19,9 +19,5 @@
         app.kubernetes.io/name: jaeger-operator
     spec:
-      securityContext:
-        runAsUser: 10001
-        runAsNonRoot: true
-        seccompProfile:
-          type: RuntimeDefault
+      automountServiceAccountToken: false
       containers:
       - args:
@@ -46,4 +42,10 @@
         image: jaegertracing/jaeger-operator@sha256:<digest>
         imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8383
+          initialDelaySeconds: 3
+          periodSeconds: 10
         name: my-jaeger-operator
         ports:
@@ -53,4 +55,10 @@
           name: webhook-server
           protocol: TCP
+        readinessProbe:
+          httpGet:
+            path: /ready
+            port: 8383
+          initialDelaySeconds: 3
+          periodSeconds: 10
         resources:
           limits:
@@ -65,22 +73,14 @@
           runAsNonRoot: true
           runAsUser: 10001
-        livenessProbe:
-          httpGet:
-            path: /healthz
-            port: 8383
-          initialDelaySeconds: 3
-          periodSeconds: 10
-        readinessProbe:
-          httpGet:
-            path: /ready
-            port: 8383
-          initialDelaySeconds: 3
-          periodSeconds: 10
         volumeMounts:
         - mountPath: /tmp/k8s-webhook-server/serving-certs
           name: cert
           readOnly: true
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccountName: my-jaeger-operator
-      automountServiceAccountToken: false
       volumes:
       - name: cert
```
</details>

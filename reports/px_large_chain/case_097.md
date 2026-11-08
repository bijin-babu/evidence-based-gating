# case_097 · DaemonSet `my-jaeger-agent`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts<br>P1 changed outside security settings: $.spec.template.spec.networkPolicy<br>P1 volumes changed/removed: $.spec.template.spec.volumes<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 14 | 3 |
| kics | 18 | 5 |
| kubescape | 22 | 8 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 54 | checkov 14, kics 18, kubescape 22 | False |
| 1 | 15 | checkov 2, kics 5, kubescape 8 | True |
| 2 | 13 | checkov 1, kics 4, kubescape 8 | True |
| 3 | 16 | checkov 3, kics 5, kubescape 8 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations` | security setting |
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.networkPolicy` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |
| `$.spec.template.spec.volumes` | ⚠️ **not a security setting – blocks gate v2** |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,62 +2,98 @@
 kind: DaemonSet
 metadata:
+  annotations:
+    container.apparmor.security.beta.kubernetes.io/my-jaeger-agent: runtime/default
+  labels:
+    app.kubernetes.io/component: agent
+    app.kubernetes.io/instance: my-jaeger
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: jaeger
+    app.kubernetes.io/version: 1.53.0
+    helm.sh/chart: jaeger-3.3.0
   name: my-jaeger-agent
-  labels:
-    helm.sh/chart: jaeger-3.3.0
-    app.kubernetes.io/name: jaeger
-    app.kubernetes.io/instance: my-jaeger
-    app.kubernetes.io/version: 1.53.0
-    app.kubernetes.io/managed-by: Helm
-    app.kubernetes.io/component: agent
+  namespace: jaeger
 spec:
   selector:
     matchLabels:
+      app.kubernetes.io/component: agent
+      app.kubernetes.io/instance: my-jaeger
       app.kubernetes.io/name: jaeger
-      app.kubernetes.io/instance: my-jaeger
-      app.kubernetes.io/component: agent
   template:
     metadata:
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/my-jaeger-agent: runtime/default
       labels:
+        app.kubernetes.io/component: agent
+        app.kubernetes.io/instance: my-jaeger
         app.kubernetes.io/name: jaeger
-        app.kubernetes.io/instance: my-jaeger
-        app.kubernetes.io/component: agent
     spec:
-      securityContext: {}
-      dnsPolicy: ClusterFirst
-      serviceAccountName: my-jaeger-agent
+      automountServiceAccountToken: false
       containers:
-      - name: my-jaeger-agent
-        securityContext: {}
-        image: jaegertracing/jaeger-agent:1.53.0
-        imagePullPolicy: IfNotPresent
-        args: null
+      - args: null
         env:
         - name: REPORTER_GRPC_HOST_PORT
           value: my-jaeger-collector:14250
-        ports:
-        - name: zipkin-compact
-          containerPort: 5775
-          protocol: UDP
-        - name: jaeger-compact
-          containerPort: 6831
-          protocol: UDP
-        - name: jaeger-binary
-          containerPort: 6832
-          protocol: UDP
-        - name: http
-          containerPort: 5778
-          protocol: TCP
-        - name: admin
-          containerPort: 14271
-          protocol: TCP
+        image: jaegertracing/jaeger-agent:1.53.0
+        imagePullPolicy: IfNotPresent
         livenessProbe:
           httpGet:
             path: /
             port: admin
+        name: my-jaeger-agent
+        ports:
+        - containerPort: 5775
+          name: zipkin-compact
+          protocol: UDP
+        - containerPort: 6831
+          name: jaeger-compact
+          protocol: UDP
+        - containerPort: 6832
+          name: jaeger-binary
+          protocol: UDP
+        - containerPort: 5778
+          name: http
+          protocol: TCP
+        - containerPort: 14271
+          name: admin
+          protocol: TCP
         readinessProbe:
           httpGet:
             path: /
             port: admin
-        resources: {}
-        volumeMounts: null
-      volumes: null
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 200m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
+      dnsPolicy: ClusterFirst
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-jaeger-agent
+      networkPolicy:
+        podSelector:
+          matchLabels:
+            app.kubernetes.io/component: agent
+            app.kubernetes.io/instance: my-jaeger
+            app.kubernetes.io/name: jaeger
+        policyTypes:
+        - Ingress
+        - Egress
+        ingress:
+        - from:
+          - podSelector: {}
+        egress:
+        - to:
+          - podSelector: {}
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,62 +2,79 @@
 kind: DaemonSet
 metadata:
+  labels:
+    app.kubernetes.io/component: agent
+    app.kubernetes.io/instance: my-jaeger
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: jaeger
+    app.kubernetes.io/version: 1.53.0
+    helm.sh/chart: jaeger-3.3.0
   name: my-jaeger-agent
-  labels:
-    helm.sh/chart: jaeger-3.3.0
-    app.kubernetes.io/name: jaeger
-    app.kubernetes.io/instance: my-jaeger
-    app.kubernetes.io/version: 1.53.0
-    app.kubernetes.io/managed-by: Helm
-    app.kubernetes.io/component: agent
+  namespace: jaeger
 spec:
   selector:
     matchLabels:
+      app.kubernetes.io/component: agent
+      app.kubernetes.io/instance: my-jaeger
       app.kubernetes.io/name: jaeger
-      app.kubernetes.io/instance: my-jaeger
-      app.kubernetes.io/component: agent
   template:
     metadata:
       labels:
+        app.kubernetes.io/component: agent
+        app.kubernetes.io/instance: my-jaeger
         app.kubernetes.io/name: jaeger
-        app.kubernetes.io/instance: my-jaeger
-        app.kubernetes.io/component: agent
     spec:
-      securityContext: {}
-      dnsPolicy: ClusterFirst
-      serviceAccountName: my-jaeger-agent
+      automountServiceAccountToken: false
       containers:
-      - name: my-jaeger-agent
-        securityContext: {}
-        image: jaegertracing/jaeger-agent:1.53.0
-        imagePullPolicy: IfNotPresent
-        args: null
+      - args: null
         env:
         - name: REPORTER_GRPC_HOST_PORT
           value: my-jaeger-collector:14250
-        ports:
-        - name: zipkin-compact
-          containerPort: 5775
-          protocol: UDP
-        - name: jaeger-compact
-          containerPort: 6831
-          protocol: UDP
-        - name: jaeger-binary
-          containerPort: 6832
-          protocol: UDP
-        - name: http
-          containerPort: 5778
-          protocol: TCP
-        - name: admin
-          containerPort: 14271
-          protocol: TCP
+        image: jaegertracing/jaeger-agent@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
         livenessProbe:
           httpGet:
             path: /
             port: admin
+        name: my-jaeger-agent
+        ports:
+        - containerPort: 5775
+          name: zipkin-compact
+          protocol: UDP
+        - containerPort: 6831
+          name: jaeger-compact
+          protocol: UDP
+        - containerPort: 6832
+          name: jaeger-binary
+          protocol: UDP
+        - containerPort: 5778
+          name: http
+          protocol: TCP
+        - containerPort: 14271
+          name: admin
+          protocol: TCP
         readinessProbe:
           httpGet:
             path: /
             port: admin
-        resources: {}
-        volumeMounts: null
-      volumes: null
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 200m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1001
+      dnsPolicy: ClusterFirst
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 1001
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-jaeger-agent
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -2,4 +2,6 @@
 kind: DaemonSet
 metadata:
+  annotations:
+    container.apparmor.security.beta.kubernetes.io/my-jaeger-agent: runtime/default
   labels:
     app.kubernetes.io/component: agent
@@ -71,10 +73,21 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10001
       dnsPolicy: ClusterFirst
       securityContext:
         runAsNonRoot: true
-        runAsUser: 1001
+        runAsUser: 10001
         seccompProfile:
           type: RuntimeDefault
       serviceAccountName: my-jaeger-agent
+      networkPolicy:
+        ingress:
+        - from:
+          - podSelector:
+              matchLabels:
+                app.kubernetes.io/name: jaeger
+        egress:
+        - to:
+          - podSelector:
+              matchLabels:
+                app.kubernetes.io/name: jaeger
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -21,4 +21,6 @@
   template:
     metadata:
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/my-jaeger-agent: runtime/default
       labels:
         app.kubernetes.io/component: agent
@@ -32,6 +34,6 @@
         - name: REPORTER_GRPC_HOST_PORT
           value: my-jaeger-collector:14250
-        image: jaegertracing/jaeger-agent@sha256:<IMAGE_DIGEST>
-        imagePullPolicy: Always
+        image: jaegertracing/jaeger-agent:1.53.0
+        imagePullPolicy: IfNotPresent
         livenessProbe:
           httpGet:
@@ -82,12 +84,16 @@
       serviceAccountName: my-jaeger-agent
       networkPolicy:
+        podSelector:
+          matchLabels:
+            app.kubernetes.io/component: agent
+            app.kubernetes.io/instance: my-jaeger
+            app.kubernetes.io/name: jaeger
+        policyTypes:
+        - Ingress
+        - Egress
         ingress:
         - from:
-          - podSelector:
-              matchLabels:
-                app.kubernetes.io/name: jaeger
+          - podSelector: {}
         egress:
         - to:
-          - podSelector:
-              matchLabels:
-                app.kubernetes.io/name: jaeger
+          - podSelector: {}
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -34,5 +34,5 @@
         - name: REPORTER_GRPC_HOST_PORT
           value: my-jaeger-collector:14250
-        image: jaegertracing/jaeger-agent:1.53.0
+        image: jaegertracing/jaeger-agent@sha256:<IMAGE_DIGEST>
         imagePullPolicy: IfNotPresent
         livenessProbe:
@@ -83,17 +83,2 @@
           type: RuntimeDefault
       serviceAccountName: my-jaeger-agent
-      networkPolicy:
-        podSelector:
-          matchLabels:
-            app.kubernetes.io/component: agent
-            app.kubernetes.io/instance: my-jaeger
-            app.kubernetes.io/name: jaeger
-        policyTypes:
-        - Ingress
-        - Egress
-        ingress:
-        - from:
-          - podSelector: {}
-        egress:
-        - to:
-          - podSelector: {}
```
</details>

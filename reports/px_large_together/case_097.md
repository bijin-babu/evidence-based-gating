# case_097 · DaemonSet `my-jaeger-agent`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 14 | 1 |
| kics | 18 | 4 |
| kubescape | 22 | 8 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 54 | checkov 14, kics 18, kubescape 22 | False |
| 1 | 15 | checkov 2, kics 5, kubescape 8 | True |
| 2 | 13 | checkov 1, kics 4, kubescape 8 | True |
| 3 | 13 | checkov 1, kics 4, kubescape 8 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,62 +2,83 @@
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
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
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
+        image: jaegertracing/jaeger-agent@sha256:<image-digest>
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
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
         volumeMounts: null
+      dnsPolicy: ClusterFirst
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-jaeger-agent
       volumes: null
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,62 +2,83 @@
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
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
-      securityContext: {}
-      dnsPolicy: ClusterFirst
-      serviceAccountName: my-jaeger-agent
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
+        image: jaegertracing/jaeger-agent@sha256:<image-digest>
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
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
         volumeMounts: null
+      dnsPolicy: ClusterFirst
+      securityContext:
+        runAsUser: 1000
+        runAsNonRoot: true
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-jaeger-agent
+      automountServiceAccountToken: false
       volumes: null
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -19,11 +19,12 @@
   template:
     metadata:
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app.kubernetes.io/component: agent
         app.kubernetes.io/instance: my-jaeger
         app.kubernetes.io/name: jaeger
-      annotations:
-        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
+      automountServiceAccountToken: false
       containers:
       - args: null
@@ -72,13 +73,12 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
         volumeMounts: null
       dnsPolicy: ClusterFirst
       securityContext:
-        runAsUser: 1000
         runAsNonRoot: true
+        runAsUser: 10000
         seccompProfile:
           type: RuntimeDefault
       serviceAccountName: my-jaeger-agent
-      automountServiceAccountToken: false
       volumes: null
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>

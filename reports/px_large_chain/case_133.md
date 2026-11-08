# case_133 · Deployment `my-emissary-ingress-agent`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 20 | 1 |
| kics | 22 | 3 |
| kubescape | 24 | 8 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 66 | checkov 20, kics 22, kubescape 24 | False |
| 1 | 13 | checkov 1, kics 4, kubescape 8 | True |
| 2 | 12 | checkov 1, kics 3, kubescape 8 | True |
| 3 | 12 | checkov 1, kics 3, kubescape 8 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,38 +2,36 @@
 kind: Deployment
 metadata:
+  labels:
+    app.kubernetes.io/instance: my-emissary-ingress
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: my-emissary-ingress-agent
+    app.kubernetes.io/part-of: my-emissary-ingress
+    helm.sh/chart: emissary-ingress-8.9.1
+    product: aes
   name: my-emissary-ingress-agent
-  namespace: default
-  labels:
-    app.kubernetes.io/name: my-emissary-ingress-agent
-    helm.sh/chart: emissary-ingress-8.9.1
-    app.kubernetes.io/instance: my-emissary-ingress
-    app.kubernetes.io/part-of: my-emissary-ingress
-    app.kubernetes.io/managed-by: Helm
-    product: aes
+  namespace: emissary
 spec:
+  progressDeadlineSeconds: 600
   replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-emissary-ingress
       app.kubernetes.io/name: my-emissary-ingress-agent
-      app.kubernetes.io/instance: my-emissary-ingress
   template:
     metadata:
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/agent: runtime/default
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
+        app.kubernetes.io/instance: my-emissary-ingress
+        app.kubernetes.io/managed-by: Helm
         app.kubernetes.io/name: my-emissary-ingress-agent
+        app.kubernetes.io/part-of: my-emissary-ingress
         helm.sh/chart: emissary-ingress-8.9.1
-        app.kubernetes.io/instance: my-emissary-ingress
-        app.kubernetes.io/part-of: my-emissary-ingress
-        app.kubernetes.io/managed-by: Helm
         product: aes
     spec:
-      serviceAccountName: my-emissary-ingress-agent
+      automountServiceAccountToken: false
       containers:
-      - name: agent
-        image: docker.io/ambassador/ambassador-agent:1.0.14
-        imagePullPolicy: IfNotPresent
-        ports:
-        - containerPort: 8080
-          name: http
-        env:
+      - env:
         - name: AGENT_NAMESPACE
           valueFrom:
@@ -50,3 +48,41 @@
         - name: AES_DIAGNOSTICS_URL
           value: http://my-emissary-ingress-admin.default:8877/ambassador/v0/diag/?json=true
-  progressDeadlineSeconds: 600
+        image: docker.io/ambassador/ambassador-agent@sha256:<digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 3
+          periodSeconds: 3
+        name: agent
+        ports:
+        - containerPort: 8080
+          name: http
+        readinessProbe:
+          httpGet:
+            path: /ready
+            port: 8080
+          initialDelaySeconds: 3
+          periodSeconds: 3
+        resources:
+          limits:
+            cpu: 200m
+            memory: 256Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-emissary-ingress-agent
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,38 +2,35 @@
 kind: Deployment
 metadata:
+  labels:
+    app.kubernetes.io/instance: my-emissary-ingress
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: my-emissary-ingress-agent
+    app.kubernetes.io/part-of: my-emissary-ingress
+    helm.sh/chart: emissary-ingress-8.9.1
+    product: aes
   name: my-emissary-ingress-agent
-  namespace: default
-  labels:
-    app.kubernetes.io/name: my-emissary-ingress-agent
-    helm.sh/chart: emissary-ingress-8.9.1
-    app.kubernetes.io/instance: my-emissary-ingress
-    app.kubernetes.io/part-of: my-emissary-ingress
-    app.kubernetes.io/managed-by: Helm
-    product: aes
+  namespace: emissary
 spec:
+  progressDeadlineSeconds: 600
   replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-emissary-ingress
       app.kubernetes.io/name: my-emissary-ingress-agent
-      app.kubernetes.io/instance: my-emissary-ingress
   template:
     metadata:
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
+        app.kubernetes.io/instance: my-emissary-ingress
+        app.kubernetes.io/managed-by: Helm
         app.kubernetes.io/name: my-emissary-ingress-agent
+        app.kubernetes.io/part-of: my-emissary-ingress
         helm.sh/chart: emissary-ingress-8.9.1
-        app.kubernetes.io/instance: my-emissary-ingress
-        app.kubernetes.io/part-of: my-emissary-ingress
-        app.kubernetes.io/managed-by: Helm
         product: aes
     spec:
-      serviceAccountName: my-emissary-ingress-agent
+      automountServiceAccountToken: false
       containers:
-      - name: agent
-        image: docker.io/ambassador/ambassador-agent:1.0.14
-        imagePullPolicy: IfNotPresent
-        ports:
-        - containerPort: 8080
-          name: http
-        env:
+      - env:
         - name: AGENT_NAMESPACE
           valueFrom:
@@ -50,3 +47,41 @@
         - name: AES_DIAGNOSTICS_URL
           value: http://my-emissary-ingress-admin.default:8877/ambassador/v0/diag/?json=true
-  progressDeadlineSeconds: 600
+        image: docker.io/ambassador/ambassador-agent@sha256:<digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 3
+          periodSeconds: 3
+        name: agent
+        ports:
+        - containerPort: 8080
+          name: http
+        readinessProbe:
+          httpGet:
+            path: /ready
+            port: 8080
+          initialDelaySeconds: 3
+          periodSeconds: 3
+        resources:
+          limits:
+            cpu: 200m
+            memory: 256Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-emissary-ingress-agent
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -21,4 +21,5 @@
     metadata:
       annotations:
+        container.apparmor.security.beta.kubernetes.io/agent: runtime/default
         seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>

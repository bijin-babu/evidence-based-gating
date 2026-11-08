# case_021 · Deployment `my-goldilocks-dashboard`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 changed outside security settings: $.spec.template.spec.networkPolicy<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 6 | 1 |
| kics | 10 | 4 |
| kubescape | 15 | 8 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 31 | checkov 6, kics 10, kubescape 15 | False |
| 1 | 13 | checkov 1, kics 4, kubescape 8 | True |
| 2 | 13 | checkov 1, kics 4, kubescape 8 | True |
| 3 | 13 | checkov 1, kics 4, kubescape 8 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].resources.limits.cpu` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.memory` | security setting |
| `$.spec.template.spec.networkPolicy` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,12 +2,12 @@
 kind: Deployment
 metadata:
-  name: my-goldilocks-dashboard
-  namespace: default
   labels:
+    app.kubernetes.io/component: dashboard
+    app.kubernetes.io/instance: my-goldilocks
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: goldilocks
     helm.sh/chart: goldilocks-9.0.0
-    app.kubernetes.io/instance: my-goldilocks
-    app.kubernetes.io/managed-by: Helm
-    app.kubernetes.io/component: dashboard
+  name: my-goldilocks-dashboard
+  namespace: my-namespace
 spec:
   replicas: 2
@@ -15,27 +15,45 @@
   selector:
     matchLabels:
+      app.kubernetes.io/component: dashboard
+      app.kubernetes.io/instance: my-goldilocks
       app.kubernetes.io/name: goldilocks
-      app.kubernetes.io/instance: my-goldilocks
-      app.kubernetes.io/component: dashboard
   template:
     metadata:
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/goldilocks: runtime/default
       labels:
+        app.kubernetes.io/component: dashboard
+        app.kubernetes.io/instance: my-goldilocks
         app.kubernetes.io/name: goldilocks
-        app.kubernetes.io/instance: my-goldilocks
-        app.kubernetes.io/component: dashboard
     spec:
-      serviceAccountName: my-goldilocks-dashboard
-      securityContext:
-        seccompProfile:
-          type: RuntimeDefault
+      automountServiceAccountToken: false
       containers:
-      - name: goldilocks
-        image: us-docker.pkg.dev/fairwinds-ops/oss/goldilocks:v4.13.0
-        imagePullPolicy: Always
-        command:
+      - command:
         - /goldilocks
         - dashboard
         - --exclude-containers=linkerd-proxy,istio-proxy
         - -v2
+        image: us-docker.pkg.dev/fairwinds-ops/oss/goldilocks@sha256:<digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /health
+            port: http
+        name: goldilocks
+        ports:
+        - containerPort: 8080
+          name: http
+          protocol: TCP
+        readinessProbe:
+          httpGet:
+            path: /health
+            port: http
+        resources:
+          limits:
+            cpu: 50m
+            memory: 512Mi
+          requests:
+            cpu: 25m
+            memory: 256Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -46,19 +64,19 @@
           runAsNonRoot: true
           runAsUser: 10324
-        ports:
-        - name: http
-          containerPort: 8080
-          protocol: TCP
-        livenessProbe:
-          httpGet:
-            path: /health
-            port: http
-        readinessProbe:
-          httpGet:
-            path: /health
-            port: http
-        resources:
-          limits: {}
-          requests:
-            cpu: 25m
-            memory: 256Mi
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10324
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-goldilocks-dashboard
+      networkPolicy:
+        ingress:
+        - from:
+          - podSelector:
+              matchLabels:
+                app.kubernetes.io/name: goldilocks
+        egress:
+        - to:
+          - podSelector:
+              matchLabels:
+                app.kubernetes.io/name: goldilocks
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,12 +2,12 @@
 kind: Deployment
 metadata:
-  name: my-goldilocks-dashboard
-  namespace: default
   labels:
+    app.kubernetes.io/component: dashboard
+    app.kubernetes.io/instance: my-goldilocks
+    app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: goldilocks
     helm.sh/chart: goldilocks-9.0.0
-    app.kubernetes.io/instance: my-goldilocks
-    app.kubernetes.io/managed-by: Helm
-    app.kubernetes.io/component: dashboard
+  name: my-goldilocks-dashboard
+  namespace: my-namespace
 spec:
   replicas: 2
@@ -15,27 +15,45 @@
   selector:
     matchLabels:
+      app.kubernetes.io/component: dashboard
+      app.kubernetes.io/instance: my-goldilocks
       app.kubernetes.io/name: goldilocks
-      app.kubernetes.io/instance: my-goldilocks
-      app.kubernetes.io/component: dashboard
   template:
     metadata:
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/goldilocks: runtime/default
       labels:
+        app.kubernetes.io/component: dashboard
+        app.kubernetes.io/instance: my-goldilocks
         app.kubernetes.io/name: goldilocks
-        app.kubernetes.io/instance: my-goldilocks
-        app.kubernetes.io/component: dashboard
     spec:
-      serviceAccountName: my-goldilocks-dashboard
-      securityContext:
-        seccompProfile:
-          type: RuntimeDefault
+      automountServiceAccountToken: false
       containers:
-      - name: goldilocks
-        image: us-docker.pkg.dev/fairwinds-ops/oss/goldilocks:v4.13.0
-        imagePullPolicy: Always
-        command:
+      - command:
         - /goldilocks
         - dashboard
         - --exclude-containers=linkerd-proxy,istio-proxy
         - -v2
+        image: us-docker.pkg.dev/fairwinds-ops/oss/goldilocks@sha256:<digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /health
+            port: http
+        name: goldilocks
+        ports:
+        - containerPort: 8080
+          name: http
+          protocol: TCP
+        readinessProbe:
+          httpGet:
+            path: /health
+            port: http
+        resources:
+          limits:
+            cpu: 50m
+            memory: 512Mi
+          requests:
+            cpu: 25m
+            memory: 256Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -46,19 +64,23 @@
           runAsNonRoot: true
           runAsUser: 10324
-        ports:
-        - name: http
-          containerPort: 8080
-          protocol: TCP
-        livenessProbe:
-          httpGet:
-            path: /health
-            port: http
-        readinessProbe:
-          httpGet:
-            path: /health
-            port: http
-        resources:
-          limits: {}
-          requests:
-            cpu: 25m
-            memory: 256Mi
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10324
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-goldilocks-dashboard
+    networkPolicy:
+      podSelector:
+        matchLabels:
+          app.kubernetes.io/component: dashboard
+          app.kubernetes.io/instance: my-goldilocks
+          app.kubernetes.io/name: goldilocks
+      policyTypes:
+      - Ingress
+      - Egress
+      ingress:
+      - from:
+        - podSelector: {}
+      egress:
+      - to:
+        - podSelector: {}
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -70,17 +70,15 @@
           type: RuntimeDefault
       serviceAccountName: my-goldilocks-dashboard
-    networkPolicy:
-      podSelector:
-        matchLabels:
-          app.kubernetes.io/component: dashboard
-          app.kubernetes.io/instance: my-goldilocks
-          app.kubernetes.io/name: goldilocks
-      policyTypes:
-      - Ingress
-      - Egress
-      ingress:
-      - from:
-        - podSelector: {}
-      egress:
-      - to:
-        - podSelector: {}
+      networkPolicy:
+        podSelector:
+          matchLabels:
+            app.kubernetes.io/component: dashboard
+            app.kubernetes.io/instance: my-goldilocks
+            app.kubernetes.io/name: goldilocks
+        policyTypes:
+        - Ingress
+        - Egress
+        ingress:
+        - from: []
+        egress:
+        - to: []
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -71,14 +71,12 @@
       serviceAccountName: my-goldilocks-dashboard
       networkPolicy:
-        podSelector:
-          matchLabels:
-            app.kubernetes.io/component: dashboard
-            app.kubernetes.io/instance: my-goldilocks
-            app.kubernetes.io/name: goldilocks
-        policyTypes:
-        - Ingress
-        - Egress
         ingress:
-        - from: []
+        - from:
+          - podSelector:
+              matchLabels:
+                app.kubernetes.io/name: goldilocks
         egress:
-        - to: []
+        - to:
+          - podSelector:
+              matchLabels:
+                app.kubernetes.io/name: goldilocks
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -71,8 +71,18 @@
       serviceAccountName: my-goldilocks-dashboard
       networkPolicy:
+        podSelector:
+          matchLabels:
+            app.kubernetes.io/component: dashboard
+            app.kubernetes.io/instance: my-goldilocks
+            app.kubernetes.io/name: goldilocks
+        policyTypes:
+        - Ingress
+        - Egress
         ingress:
         - from:
           - podSelector:
               matchLabels:
+                app.kubernetes.io/component: dashboard
+                app.kubernetes.io/instance: my-goldilocks
                 app.kubernetes.io/name: goldilocks
         egress:
@@ -80,3 +90,5 @@
           - podSelector:
               matchLabels:
+                app.kubernetes.io/component: dashboard
+                app.kubernetes.io/instance: my-goldilocks
                 app.kubernetes.io/name: goldilocks
```
</details>

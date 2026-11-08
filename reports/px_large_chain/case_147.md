# case_147 · Deployment `my-rbac-manager`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 labels changed: $.spec.template.metadata.labels.app.kubernetes.io/instance, $.spec.template.metadata.labels.app.kubernetes.io/managed-by (+2 more)<br>P1 changed outside security settings: $.spec.template.spec.+networkPolicy<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 6 | 1 |
| kics | 8 | 3 |
| kubescape | 13 | 7 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 27 | checkov 6, kics 8, kubescape 13 | False |
| 1 | 11 | checkov 1, kics 3, kubescape 7 | True |
| 2 | 11 | checkov 1, kics 3, kubescape 7 | True |
| 3 | 11 | checkov 1, kics 3, kubescape 7 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.labels.app.kubernetes.io/instance` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/managed-by` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/name` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/version` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.metadata.labels.app.kubernetes.io/instance` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/managed-by` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.app.kubernetes.io/version` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.+networkPolicy` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,10 +2,15 @@
 kind: Deployment
 metadata:
-  name: my-rbac-manager
   labels:
     app: rbac-manager
+    app.kubernetes.io/instance: my-rbac-manager
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: rbac-manager
+    app.kubernetes.io/version: 1.21.0
     chart: rbac-manager-1.21.0
+    heritage: Helm
     release: my-rbac-manager
-    heritage: Helm
+  name: my-rbac-manager
+  namespace: my-namespace
 spec:
   replicas: 1
@@ -16,30 +21,47 @@
   template:
     metadata:
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/rbac-manager: runtime/default
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app: rbac-manager
+        app.kubernetes.io/instance: my-rbac-manager
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: rbac-manager
+        app.kubernetes.io/version: 1.21.0
         release: my-rbac-manager
     spec:
-      serviceAccountName: my-rbac-manager
-      securityContext: {}
+      automountServiceAccountToken: false
       containers:
-      - name: rbac-manager
-        image: quay.io/reactiveops/rbac-manager:v1.9.0
+      - command:
+        - /rbac-manager
+        image: quay.io/reactiveops/rbac-manager@sha256:<image_digest>
         imagePullPolicy: Always
-        command:
-        - /rbac-manager
-        readinessProbe:
+        livenessProbe:
           httpGet:
-            scheme: HTTP
             path: /metrics
             port: 8042
-          initialDelaySeconds: 5
-          timeoutSeconds: 3
-          periodSeconds: 3
+            scheme: HTTP
+        name: rbac-manager
+        ports:
+        - containerPort: 8042
+          name: http-metrics
+          protocol: TCP
+        readinessProbe:
           failureThreshold: 3
-        livenessProbe:
           httpGet:
-            scheme: HTTP
             path: /metrics
             port: 8042
+            scheme: HTTP
+          initialDelaySeconds: 5
+          periodSeconds: 3
+          timeoutSeconds: 3
+        resources:
+          limits:
+            cpu: 100m
+            memory: 128Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -50,13 +72,26 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-        ports:
-        - name: http-metrics
-          containerPort: 8042
-          protocol: TCP
-        resources:
-          limits:
-            cpu: 100m
-            memory: 128Mi
-          requests:
-            cpu: 100m
-            memory: 128Mi
+          runAsUser: 10000
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-rbac-manager
+      +networkPolicy:
+        podSelector:
+          matchLabels:
+            app: rbac-manager
+        policyTypes:
+        - Ingress
+        - Egress
+        ingress:
+        - from:
+          - podSelector:
+              matchLabels:
+                app: rbac-manager
+        egress:
+        - to:
+          - podSelector:
+              matchLabels:
+                app: rbac-manager
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,10 +2,15 @@
 kind: Deployment
 metadata:
-  name: my-rbac-manager
   labels:
     app: rbac-manager
     chart: rbac-manager-1.21.0
+    heritage: Helm
     release: my-rbac-manager
-    heritage: Helm
+    app.kubernetes.io/name: rbac-manager
+    app.kubernetes.io/instance: my-rbac-manager
+    app.kubernetes.io/version: 1.21.0
+    app.kubernetes.io/managed-by: Helm
+  name: my-rbac-manager
+  namespace: my-namespace
 spec:
   replicas: 1
@@ -16,30 +21,47 @@
   template:
     metadata:
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/rbac-manager: runtime/default
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app: rbac-manager
         release: my-rbac-manager
+        app.kubernetes.io/name: rbac-manager
+        app.kubernetes.io/instance: my-rbac-manager
+        app.kubernetes.io/version: 1.21.0
+        app.kubernetes.io/managed-by: Helm
     spec:
-      serviceAccountName: my-rbac-manager
-      securityContext: {}
+      automountServiceAccountToken: false
       containers:
-      - name: rbac-manager
-        image: quay.io/reactiveops/rbac-manager:v1.9.0
+      - command:
+        - /rbac-manager
+        image: quay.io/reactiveops/rbac-manager@sha256:<image_digest>
         imagePullPolicy: Always
-        command:
-        - /rbac-manager
-        readinessProbe:
+        livenessProbe:
           httpGet:
-            scheme: HTTP
             path: /metrics
             port: 8042
-          initialDelaySeconds: 5
-          timeoutSeconds: 3
-          periodSeconds: 3
+            scheme: HTTP
+        name: rbac-manager
+        ports:
+        - containerPort: 8042
+          name: http-metrics
+          protocol: TCP
+        readinessProbe:
           failureThreshold: 3
-        livenessProbe:
           httpGet:
-            scheme: HTTP
             path: /metrics
             port: 8042
+            scheme: HTTP
+          initialDelaySeconds: 5
+          periodSeconds: 3
+          timeoutSeconds: 3
+        resources:
+          limits:
+            cpu: 100m
+            memory: 128Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -50,13 +72,8 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-        ports:
-        - name: http-metrics
-          containerPort: 8042
-          protocol: TCP
-        resources:
-          limits:
-            cpu: 100m
-            memory: 128Mi
-          requests:
-            cpu: 100m
-            memory: 128Mi
+          runAsUser: 10000
+      securityContext:
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-rbac-manager
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -4,11 +4,11 @@
   labels:
     app: rbac-manager
+    app.kubernetes.io/instance: my-rbac-manager
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: rbac-manager
+    app.kubernetes.io/version: 1.21.0
     chart: rbac-manager-1.21.0
     heritage: Helm
     release: my-rbac-manager
-    app.kubernetes.io/name: rbac-manager
-    app.kubernetes.io/instance: my-rbac-manager
-    app.kubernetes.io/version: 1.21.0
-    app.kubernetes.io/managed-by: Helm
   name: my-rbac-manager
   namespace: my-namespace
@@ -26,9 +26,9 @@
       labels:
         app: rbac-manager
+        app.kubernetes.io/instance: my-rbac-manager
+        app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: rbac-manager
+        app.kubernetes.io/version: 1.21.0
         release: my-rbac-manager
-        app.kubernetes.io/name: rbac-manager
-        app.kubernetes.io/instance: my-rbac-manager
-        app.kubernetes.io/version: 1.21.0
-        app.kubernetes.io/managed-by: Helm
     spec:
       automountServiceAccountToken: false
@@ -77,3 +77,4 @@
         seccompProfile:
           type: RuntimeDefault
+        runAsNonRoot: true
       serviceAccountName: my-rbac-manager
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -74,7 +74,24 @@
           runAsUser: 10000
       securityContext:
+        runAsNonRoot: true
         runAsUser: 10000
         seccompProfile:
           type: RuntimeDefault
-        runAsNonRoot: true
       serviceAccountName: my-rbac-manager
+      +networkPolicy:
+        podSelector:
+          matchLabels:
+            app: rbac-manager
+        policyTypes:
+        - Ingress
+        - Egress
+        ingress:
+        - from:
+          - podSelector:
+              matchLabels:
+                app: rbac-manager
+        egress:
+        - to:
+          - podSelector:
+              matchLabels:
+                app: rbac-manager
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
(no change)
```
</details>

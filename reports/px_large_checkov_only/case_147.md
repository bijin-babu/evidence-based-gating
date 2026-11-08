# case_147 · Deployment `my-rbac-manager`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 6 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 6 | checkov 6 | False |
| 1 | 1 | checkov 1 | True |
| 2 | 1 | checkov 1 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations` | security setting |
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seccompProfile` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,10 +2,13 @@
 kind: Deployment
 metadata:
-  name: my-rbac-manager
+  annotations:
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
   labels:
     app: rbac-manager
     chart: rbac-manager-1.21.0
+    heritage: Helm
     release: my-rbac-manager
-    heritage: Helm
+  name: my-rbac-manager
+  namespace: my-namespace
 spec:
   replicas: 1
@@ -16,30 +19,42 @@
   template:
     metadata:
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app: rbac-manager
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
+        image: quay.io/reactiveops/rbac-manager@sha256:<digest>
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
@@ -50,13 +65,10 @@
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
+          seccompProfile:
+            type: RuntimeDefault
+      securityContext:
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-rbac-manager
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,10 +2,13 @@
 kind: Deployment
 metadata:
-  name: my-rbac-manager
+  namespace: my-namespace
   labels:
     app: rbac-manager
     chart: rbac-manager-1.21.0
+    heritage: Helm
     release: my-rbac-manager
-    heritage: Helm
+  name: my-rbac-manager
+  annotations:
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
 spec:
   replicas: 1
@@ -19,27 +22,43 @@
         app: rbac-manager
         release: my-rbac-manager
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
-      serviceAccountName: my-rbac-manager
-      securityContext: {}
+      automountServiceAccountToken: false
+      securityContext:
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       containers:
-      - name: rbac-manager
-        image: quay.io/reactiveops/rbac-manager:v1.9.0
+      - command:
+        - /rbac-manager
+        image: quay.io/reactiveops/rbac-manager@sha256:<digest>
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
@@ -50,13 +69,6 @@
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
+          seccompProfile:
+            type: RuntimeDefault
+      serviceAccountName: my-rbac-manager
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -2,5 +2,6 @@
 kind: Deployment
 metadata:
-  namespace: my-namespace
+  annotations:
+    seccomp.security.alpha.kubernetes.io/pod: runtime/default
   labels:
     app: rbac-manager
@@ -9,6 +10,5 @@
     release: my-rbac-manager
   name: my-rbac-manager
-  annotations:
-    seccomp.security.alpha.kubernetes.io/pod: runtime/default
+  namespace: my-namespace
 spec:
   replicas: 1
@@ -19,15 +19,11 @@
   template:
     metadata:
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app: rbac-manager
         release: my-rbac-manager
-      annotations:
-        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       automountServiceAccountToken: false
-      securityContext:
-        runAsUser: 10000
-        seccompProfile:
-          type: RuntimeDefault
       containers:
       - command:
@@ -72,3 +68,7 @@
           seccompProfile:
             type: RuntimeDefault
+      securityContext:
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccountName: my-rbac-manager
```
</details>

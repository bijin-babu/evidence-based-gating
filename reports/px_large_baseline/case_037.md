# case_037 · Deployment `my-plane-ce-space-wl`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 changed outside security settings: $.spec.template.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,6 +2,6 @@
 kind: Deployment
 metadata:
-  namespace: default
   name: my-plane-ce-space-wl
+  namespace: my-custom-namespace
 spec:
   replicas: 1
@@ -11,28 +11,54 @@
   template:
     metadata:
-      namespace: default
+      annotations:
+        timestamp: 2024-09-16 17:41:30.383565304 +0930 ACST m=+1.340181677
+        seccomp.security.alpha.kubernetes.io/pod: docker/default
       labels:
         app.name: default-my-plane-ce-space
-      annotations:
-        timestamp: 2024-09-16 17:41:30.383565304 +0930 ACST m=+1.340181677
     spec:
+      automountServiceAccountToken: false
+      securityContext:
+        runAsUser: 1000
+        runAsNonRoot: true
+        seccompProfile:
+          type: RuntimeDefault
       containers:
-      - name: my-plane-ce-space
-        imagePullPolicy: IfNotPresent
-        image: makeplane/plane-space:stable
+      - args:
+        - space/server.js
+        - space
+        command:
+        - node
+        image: makeplane/plane-space@sha256:<image_digest>
+        imagePullPolicy: Always
+        name: my-plane-ce-space
+        securityContext:
+          allowPrivilegeEscalation: false
+          readOnlyRootFilesystem: true
+          runAsUser: 1000
+          runAsNonRoot: true
+          capabilities:
+            drop:
+            - ALL
+        resources:
+          limits:
+            cpu: 500m
+            memory: 1000Mi
+          requests:
+            cpu: 50m
+            memory: 50Mi
         stdin: true
         tty: true
-        resources:
-          requests:
-            memory: 50Mi
-            cpu: 50m
-          limits:
-            memory: 1000Mi
-            cpu: 500m
-        command:
-        - node
-        args:
-        - space/server.js
-        - space
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 3
+          periodSeconds: 3
+        readinessProbe:
+          httpGet:
+            path: /ready
+            port: 8080
+          initialDelaySeconds: 3
+          periodSeconds: 3
       serviceAccount: my-plane-ce-srv-account
       serviceAccountName: my-plane-ce-srv-account
```

# case_023 · Deployment `my-plane-ce-api-wl`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 changed outside security settings: $.spec.template.metadata.namespace, $.spec.template.spec.containers[0].stdin (+1 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.containers[0].stdin` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].tty` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,6 +2,6 @@
 kind: Deployment
 metadata:
-  namespace: default
   name: my-plane-ce-api-wl
+  namespace: my-namespace
 spec:
   replicas: 1
@@ -11,24 +11,18 @@
   template:
     metadata:
-      namespace: default
+      annotations:
+        timestamp: 2024-09-16 17:41:30.383637693 +0930 ACST m=+1.340254066
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app.name: default-my-plane-ce-api
-      annotations:
-        timestamp: 2024-09-16 17:41:30.383637693 +0930 ACST m=+1.340254066
     spec:
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 1000
+        seccompProfile:
+          type: RuntimeDefault
+        automountServiceAccountToken: false
       containers:
-      - name: my-plane-ce-api
-        imagePullPolicy: IfNotPresent
-        image: makeplane/plane-backend:stable
-        stdin: true
-        tty: true
-        resources:
-          requests:
-            memory: 50Mi
-            cpu: 50m
-          limits:
-            memory: 1000Mi
-            cpu: 500m
-        command:
+      - command:
         - ./bin/docker-entrypoint-api.sh
         envFrom:
@@ -45,4 +39,7 @@
             name: my-plane-ce-doc-store-secrets
             optional: false
+        image: makeplane/plane-backend@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        name: my-plane-ce-api
         readinessProbe:
           failureThreshold: 30
@@ -54,4 +51,29 @@
           successThreshold: 1
           timeoutSeconds: 1
+        livenessProbe:
+          httpGet:
+            path: /
+            port: 8000
+            scheme: HTTP
+          initialDelaySeconds: 5
+          periodSeconds: 10
+          timeoutSeconds: 1
+          failureThreshold: 3
+          successThreshold: 1
+        resources:
+          limits:
+            cpu: 500m
+            memory: 1000Mi
+          requests:
+            cpu: 50m
+            memory: 50Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
       serviceAccount: my-plane-ce-srv-account
       serviceAccountName: my-plane-ce-srv-account
```

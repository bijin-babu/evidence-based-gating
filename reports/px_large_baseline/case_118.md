# case_118 · Deployment `chaos-controller-manager`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.cpu` | security setting |
| `$.spec.template.spec.containers[0].resources.limits.memory` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,46 +2,37 @@
 kind: Deployment
 metadata:
-  namespace: default
-  name: chaos-controller-manager
   labels:
-    helm.sh/chart: chaos-mesh-2.6.4
-    app.kubernetes.io/name: chaos-mesh
+    app.kubernetes.io/component: controller-manager
     app.kubernetes.io/instance: my-chaos-mesh
     app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: chaos-mesh
     app.kubernetes.io/part-of: chaos-mesh
     app.kubernetes.io/version: 2.6.4
-    app.kubernetes.io/component: controller-manager
+    helm.sh/chart: chaos-mesh-2.6.4
+  name: chaos-controller-manager
+  namespace: chaos-mesh
 spec:
   replicas: 3
   selector:
     matchLabels:
+      app.kubernetes.io/component: controller-manager
+      app.kubernetes.io/instance: my-chaos-mesh
       app.kubernetes.io/name: chaos-mesh
-      app.kubernetes.io/instance: my-chaos-mesh
-      app.kubernetes.io/component: controller-manager
   template:
     metadata:
+      annotations:
+        rollme: Kwj9I
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
-        helm.sh/chart: chaos-mesh-2.6.4
-        app.kubernetes.io/name: chaos-mesh
+        app.kubernetes.io/component: controller-manager
         app.kubernetes.io/instance: my-chaos-mesh
         app.kubernetes.io/managed-by: Helm
+        app.kubernetes.io/name: chaos-mesh
         app.kubernetes.io/part-of: chaos-mesh
         app.kubernetes.io/version: 2.6.4
-        app.kubernetes.io/component: controller-manager
-      annotations:
-        rollme: Kwj9I
+        helm.sh/chart: chaos-mesh-2.6.4
     spec:
-      securityContext: {}
-      serviceAccountName: chaos-controller-manager
       containers:
-      - name: chaos-mesh
-        image: ghcr.io/chaos-mesh/chaos-mesh:v2.6.4
-        imagePullPolicy: IfNotPresent
-        resources:
-          limits: {}
-          requests:
-            cpu: 25m
-            memory: 256Mi
-        command:
+      - command:
         - /usr/local/bin/chaos-controller-manager
         env:
@@ -118,23 +109,46 @@
         - name: LEADER_ELECT_RETRY_PERIOD
           value: 2s
+        image: ghcr.io/chaos-mesh/chaos-mesh@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
+        name: chaos-mesh
+        ports:
+        - containerPort: 10250
+          name: webhook
+        - containerPort: 10080
+          name: http
+        - containerPort: 10081
+          name: pprof
+        - containerPort: 10082
+          name: ctrl
+        resources:
+          limits:
+            cpu: 50m
+            memory: 512Mi
+          requests:
+            cpu: 25m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
         volumeMounts:
-        - name: webhook-certs
-          mountPath: /etc/webhook/certs
+        - mountPath: /etc/webhook/certs
+          name: webhook-certs
           readOnly: true
-        - name: chaos-daemon-client-cert
-          mountPath: /etc/chaos-daemon/cert
+        - mountPath: /etc/chaos-daemon/cert
+          name: chaos-daemon-client-cert
           readOnly: true
-        - name: chaosd-client-cert
-          mountPath: /etc/chaosd/cert
+        - mountPath: /etc/chaosd/cert
+          name: chaosd-client-cert
           readOnly: true
-        ports:
-        - name: webhook
-          containerPort: 10250
-        - name: http
-          containerPort: 10080
-        - name: pprof
-          containerPort: 10081
-        - name: ctrl
-          containerPort: 10082
+      securityContext:
+        runAsUser: 1000
+        runAsNonRoot: true
+        automountServiceAccountToken: false
+      serviceAccountName: chaos-controller-manager
       volumes:
       - name: webhook-certs
```

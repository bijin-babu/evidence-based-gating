# case_053 · Deployment `my-volsync`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image, $.spec.template.spec.containers[1].image<br>P1 container command/args changed: $.spec.template.spec.containers[1].args[3], $.spec.template.spec.containers[1].args[4] (+3 more)<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[1].args[3]` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[1].args[4]` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[1].args[5]` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[1].args[6]` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[1].args[7]` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[1].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[1].imagePullPolicy` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,42 +2,33 @@
 kind: Deployment
 metadata:
-  name: my-volsync
   labels:
+    app.kubernetes.io/instance: my-volsync
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: volsync
+    app.kubernetes.io/version: 0.10.0
     control-plane: my-volsync-controller
     helm.sh/chart: volsync-0.10.0
-    app.kubernetes.io/name: volsync
-    app.kubernetes.io/instance: my-volsync
-    app.kubernetes.io/version: 0.10.0
-    app.kubernetes.io/managed-by: Helm
+  name: my-volsync
+  namespace: non-default-namespace
 spec:
   replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-volsync
+      app.kubernetes.io/name: volsync
       control-plane: my-volsync-controller
-      app.kubernetes.io/name: volsync
-      app.kubernetes.io/instance: my-volsync
   template:
     metadata:
       annotations:
         kubectl.kubernetes.io/default-container: manager
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
+        app.kubernetes.io/instance: my-volsync
+        app.kubernetes.io/name: volsync
         control-plane: my-volsync-controller
-        app.kubernetes.io/name: volsync
-        app.kubernetes.io/instance: my-volsync
     spec:
-      serviceAccountName: my-volsync
-      securityContext:
-        runAsNonRoot: true
-        runAsUser: 65534
+      automountServiceAccountToken: false
       containers:
-      - name: kube-rbac-proxy
-        securityContext:
-          allowPrivilegeEscalation: false
-          capabilities:
-            drop:
-            - ALL
-          readOnlyRootFilesystem: true
-        image: quay.io/brancz/kube-rbac-proxy:v0.17.1
-        args:
+      - args:
         - --secure-listen-address=0.0.0.0:8443
         - --upstream=http://127.0.0.1:8080/
@@ -45,8 +36,10 @@
         - --tls-min-version=VersionTLS12
         - --v=0
+        image: quay.io/brancz/kube-rbac-proxy@sha256:abcdef1234567890
+        name: kube-rbac-proxy
         ports:
         - containerPort: 8443
+          name: https
           protocol: TCP
-          name: https
         resources:
           limits:
@@ -56,19 +49,36 @@
             cpu: 5m
             memory: 64Mi
-      - name: manager
-        args:
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8443
+          initialDelaySeconds: 15
+          periodSeconds: 20
+        readinessProbe:
+          httpGet:
+            path: /readyz
+            port: 8443
+          initialDelaySeconds: 5
+          periodSeconds: 10
+      - args:
         - --health-probe-bind-address=:8081
         - --metrics-bind-address=127.0.0.1:8080
         - --leader-elect
-        - --rclone-container-image=quay.io/backube/volsync:0.10.0
-        - --restic-container-image=quay.io/backube/volsync:0.10.0
-        - --rsync-container-image=quay.io/backube/volsync:0.10.0
-        - --rsync-tls-container-image=quay.io/backube/volsync:0.10.0
-        - --syncthing-container-image=quay.io/backube/volsync:0.10.0
+        - --rclone-container-image=quay.io/backube/volsync@sha256:abcdef1234567890
+        - --restic-container-image=quay.io/backube/volsync@sha256:abcdef1234567890
+        - --rsync-container-image=quay.io/backube/volsync@sha256:abcdef1234567890
+        - --rsync-tls-container-image=quay.io/backube/volsync@sha256:abcdef1234567890
+        - --syncthing-container-image=quay.io/backube/volsync@sha256:abcdef1234567890
         - --scc-name=volsync-privileged-mover
         command:
         - /manager
-        image: quay.io/backube/volsync:0.10.0
-        imagePullPolicy: IfNotPresent
+        image: quay.io/backube/volsync@sha256:abcdef1234567890
+        imagePullPolicy: Always
         livenessProbe:
           httpGet:
@@ -77,4 +87,5 @@
           initialDelaySeconds: 15
           periodSeconds: 20
+        name: manager
         readinessProbe:
           httpGet:
@@ -97,9 +108,13 @@
           readOnlyRootFilesystem: true
         volumeMounts:
-        - name: tempdir
-          mountPath: /tmp
+        - mountPath: /tmp
+          name: tempdir
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 65534
+      serviceAccountName: my-volsync
       terminationGracePeriodSeconds: 10
       volumes:
-      - name: tempdir
-        emptyDir:
+      - emptyDir:
           medium: Memory
+        name: tempdir
```

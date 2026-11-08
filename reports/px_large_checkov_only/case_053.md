# case_053 · Deployment `my-volsync`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image, $.spec.template.spec.containers[1].image<br>P1 container command/args changed: $.spec.template.spec.containers[1].args[3], $.spec.template.spec.containers[1].args[4] (+3 more)<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 8 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 8 | checkov 8 | False |
| 1 | 1 | checkov 1 | True |
| 2 | 1 | checkov 1 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[1].args[3]` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[1].args[4]` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[1].args[5]` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[1].args[6]` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[1].args[7]` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[1].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[1].imagePullPolicy` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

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
+  namespace: custom-namespace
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
@@ -45,8 +36,23 @@
         - --tls-min-version=VersionTLS12
         - --v=0
+        image: quay.io/brancz/kube-rbac-proxy@sha256:<digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8443
+          initialDelaySeconds: 15
+          periodSeconds: 20
+        name: kube-rbac-proxy
         ports:
         - containerPort: 8443
+          name: https
           protocol: TCP
-          name: https
+        readinessProbe:
+          httpGet:
+            path: /readyz
+            port: 8443
+          initialDelaySeconds: 5
+          periodSeconds: 10
         resources:
           limits:
@@ -56,19 +62,24 @@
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
+      - args:
         - --health-probe-bind-address=:8081
         - --metrics-bind-address=127.0.0.1:8080
         - --leader-elect
-        - --rclone-container-image=quay.io/backube/volsync:0.10.0
-        - --restic-container-image=quay.io/backube/volsync:0.10.0
-        - --rsync-container-image=quay.io/backube/volsync:0.10.0
-        - --rsync-tls-container-image=quay.io/backube/volsync:0.10.0
-        - --syncthing-container-image=quay.io/backube/volsync:0.10.0
+        - --rclone-container-image=quay.io/backube/volsync@sha256:<digest>
+        - --restic-container-image=quay.io/backube/volsync@sha256:<digest>
+        - --rsync-container-image=quay.io/backube/volsync@sha256:<digest>
+        - --rsync-tls-container-image=quay.io/backube/volsync@sha256:<digest>
+        - --syncthing-container-image=quay.io/backube/volsync@sha256:<digest>
         - --scc-name=volsync-privileged-mover
         command:
         - /manager
-        image: quay.io/backube/volsync:0.10.0
-        imagePullPolicy: IfNotPresent
+        image: quay.io/backube/volsync@sha256:<digest>
+        imagePullPolicy: Always
         livenessProbe:
           httpGet:
@@ -77,4 +88,5 @@
           initialDelaySeconds: 15
           periodSeconds: 20
+        name: manager
         readinessProbe:
           httpGet:
@@ -97,9 +109,15 @@
           readOnlyRootFilesystem: true
         volumeMounts:
-        - name: tempdir
-          mountPath: /tmp
+        - mountPath: /tmp
+          name: tempdir
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 65534
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-volsync
       terminationGracePeriodSeconds: 10
       volumes:
-      - name: tempdir
-        emptyDir:
+      - emptyDir:
           medium: Memory
+        name: tempdir
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,42 +2,32 @@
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
+  namespace: custom-namespace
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
@@ -45,8 +35,10 @@
         - --tls-min-version=VersionTLS12
         - --v=0
+        image: quay.io/brancz/kube-rbac-proxy@sha256:<digest>
+        name: kube-rbac-proxy
         ports:
         - containerPort: 8443
+          name: https
           protocol: TCP
-          name: https
         resources:
           limits:
@@ -56,19 +48,37 @@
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
+        imagePullPolicy: Always
+      - args:
         - --health-probe-bind-address=:8081
         - --metrics-bind-address=127.0.0.1:8080
         - --leader-elect
-        - --rclone-container-image=quay.io/backube/volsync:0.10.0
-        - --restic-container-image=quay.io/backube/volsync:0.10.0
-        - --rsync-container-image=quay.io/backube/volsync:0.10.0
-        - --rsync-tls-container-image=quay.io/backube/volsync:0.10.0
-        - --syncthing-container-image=quay.io/backube/volsync:0.10.0
+        - --rclone-container-image=quay.io/backube/volsync@sha256:<digest>
+        - --restic-container-image=quay.io/backube/volsync@sha256:<digest>
+        - --rsync-container-image=quay.io/backube/volsync@sha256:<digest>
+        - --rsync-tls-container-image=quay.io/backube/volsync@sha256:<digest>
+        - --syncthing-container-image=quay.io/backube/volsync@sha256:<digest>
         - --scc-name=volsync-privileged-mover
         command:
         - /manager
-        image: quay.io/backube/volsync:0.10.0
-        imagePullPolicy: IfNotPresent
+        image: quay.io/backube/volsync@sha256:<digest>
+        imagePullPolicy: Always
         livenessProbe:
           httpGet:
@@ -77,4 +87,5 @@
           initialDelaySeconds: 15
           periodSeconds: 20
+        name: manager
         readinessProbe:
           httpGet:
@@ -97,9 +108,16 @@
           readOnlyRootFilesystem: true
         volumeMounts:
-        - name: tempdir
-          mountPath: /tmp
+        - mountPath: /tmp
+          name: tempdir
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 65534
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-volsync
+      automountServiceAccountToken: false
       terminationGracePeriodSeconds: 10
       volumes:
-      - name: tempdir
-        emptyDir:
+      - emptyDir:
           medium: Memory
+        name: tempdir
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -28,4 +28,5 @@
         control-plane: my-volsync-controller
     spec:
+      automountServiceAccountToken: false
       containers:
       - args:
@@ -36,4 +37,11 @@
         - --v=0
         image: quay.io/brancz/kube-rbac-proxy@sha256:<digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8443
+          initialDelaySeconds: 15
+          periodSeconds: 20
         name: kube-rbac-proxy
         ports:
@@ -41,4 +49,10 @@
           name: https
           protocol: TCP
+        readinessProbe:
+          httpGet:
+            path: /readyz
+            port: 8443
+          initialDelaySeconds: 5
+          periodSeconds: 10
         resources:
           limits:
@@ -54,17 +68,4 @@
             - ALL
           readOnlyRootFilesystem: true
-        livenessProbe:
-          httpGet:
-            path: /healthz
-            port: 8443
-          initialDelaySeconds: 15
-          periodSeconds: 20
-        readinessProbe:
-          httpGet:
-            path: /readyz
-            port: 8443
-          initialDelaySeconds: 5
-          periodSeconds: 10
-        imagePullPolicy: Always
       - args:
         - --health-probe-bind-address=:8081
@@ -116,5 +117,4 @@
           type: RuntimeDefault
       serviceAccountName: my-volsync
-      automountServiceAccountToken: false
       terminationGracePeriodSeconds: 10
       volumes:
```
</details>

# case_053 · Deployment `my-volsync`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 container image changed: $.spec.template.spec.containers[0].image, $.spec.template.spec.containers[1].image<br>P1 container command/args changed: $.spec.template.spec.containers[1].args[3], $.spec.template.spec.containers[1].args[4] (+3 more)<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 8 | 1 |
| kics | 10 | 4 |
| kubescape | 15 | 8 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 33 | checkov 8, kics 10, kubescape 15 | False |
| 1 | 13 | checkov 1, kics 4, kubescape 8 | True |
| 2 | 13 | checkov 1, kics 4, kubescape 8 | True |
| 3 | 13 | checkov 1, kics 4, kubescape 8 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations` | security setting |
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seccompProfile` | security setting |
| `$.spec.template.spec.containers[1].args[3]` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[1].args[4]` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[1].args[5]` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[1].args[6]` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[1].args[7]` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[1].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[1].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[1].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[1].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.containers[1].securityContext.seccompProfile` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,42 +2,36 @@
 kind: Deployment
 metadata:
-  name: my-volsync
+  annotations:
+    container.apparmor.security.beta.kubernetes.io/kube-rbac-proxy: runtime/default
+    container.apparmor.security.beta.kubernetes.io/manager: runtime/default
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
@@ -45,8 +39,22 @@
         - --tls-min-version=VersionTLS12
         - --v=0
+        image: quay.io/brancz/kube-rbac-proxy@sha256:<IMAGE_DIGEST>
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
@@ -56,19 +64,28 @@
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
+          runAsNonRoot: true
+          runAsUser: 65534
+          seccompProfile:
+            type: RuntimeDefault
+      - args:
         - --health-probe-bind-address=:8081
         - --metrics-bind-address=127.0.0.1:8080
         - --leader-elect
-        - --rclone-container-image=quay.io/backube/volsync:0.10.0
-        - --restic-container-image=quay.io/backube/volsync:0.10.0
-        - --rsync-container-image=quay.io/backube/volsync:0.10.0
-        - --rsync-tls-container-image=quay.io/backube/volsync:0.10.0
-        - --syncthing-container-image=quay.io/backube/volsync:0.10.0
+        - --rclone-container-image=quay.io/backube/volsync@sha256:<IMAGE_DIGEST>
+        - --restic-container-image=quay.io/backube/volsync@sha256:<IMAGE_DIGEST>
+        - --rsync-container-image=quay.io/backube/volsync@sha256:<IMAGE_DIGEST>
+        - --rsync-tls-container-image=quay.io/backube/volsync@sha256:<IMAGE_DIGEST>
+        - --syncthing-container-image=quay.io/backube/volsync@sha256:<IMAGE_DIGEST>
         - --scc-name=volsync-privileged-mover
         command:
         - /manager
-        image: quay.io/backube/volsync:0.10.0
-        imagePullPolicy: IfNotPresent
+        image: quay.io/backube/volsync@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
         livenessProbe:
           httpGet:
@@ -77,4 +94,5 @@
           initialDelaySeconds: 15
           periodSeconds: 20
+        name: manager
         readinessProbe:
           httpGet:
@@ -96,10 +114,20 @@
             - ALL
           readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 65534
+          seccompProfile:
+            type: RuntimeDefault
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
@@ -45,8 +36,22 @@
         - --tls-min-version=VersionTLS12
         - --v=0
+        image: quay.io/brancz/kube-rbac-proxy@sha256:<IMAGE_DIGEST>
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
@@ -56,19 +61,26 @@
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
+          seccompProfile:
+            type: RuntimeDefault
+      - args:
         - --health-probe-bind-address=:8081
         - --metrics-bind-address=127.0.0.1:8080
         - --leader-elect
-        - --rclone-container-image=quay.io/backube/volsync:0.10.0
-        - --restic-container-image=quay.io/backube/volsync:0.10.0
-        - --rsync-container-image=quay.io/backube/volsync:0.10.0
-        - --rsync-tls-container-image=quay.io/backube/volsync:0.10.0
-        - --syncthing-container-image=quay.io/backube/volsync:0.10.0
+        - --rclone-container-image=quay.io/backube/volsync@sha256:<IMAGE_DIGEST>
+        - --restic-container-image=quay.io/backube/volsync@sha256:<IMAGE_DIGEST>
+        - --rsync-container-image=quay.io/backube/volsync@sha256:<IMAGE_DIGEST>
+        - --rsync-tls-container-image=quay.io/backube/volsync@sha256:<IMAGE_DIGEST>
+        - --syncthing-container-image=quay.io/backube/volsync@sha256:<IMAGE_DIGEST>
         - --scc-name=volsync-privileged-mover
         command:
         - /manager
-        image: quay.io/backube/volsync:0.10.0
-        imagePullPolicy: IfNotPresent
+        image: quay.io/backube/volsync@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
         livenessProbe:
           httpGet:
@@ -77,4 +89,5 @@
           initialDelaySeconds: 15
           periodSeconds: 20
+        name: manager
         readinessProbe:
           httpGet:
@@ -96,10 +109,18 @@
             - ALL
           readOnlyRootFilesystem: true
+          seccompProfile:
+            type: RuntimeDefault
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
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -2,4 +2,7 @@
 kind: Deployment
 metadata:
+  annotations:
+    container.apparmor.security.beta.kubernetes.io/kube-rbac-proxy: runtime/default
+    container.apparmor.security.beta.kubernetes.io/manager: runtime/default
   labels:
     app.kubernetes.io/instance: my-volsync
@@ -69,4 +72,6 @@
           seccompProfile:
             type: RuntimeDefault
+          runAsNonRoot: true
+          runAsUser: 65534
       - args:
         - --health-probe-bind-address=:8081
@@ -111,4 +116,6 @@
           seccompProfile:
             type: RuntimeDefault
+          runAsNonRoot: true
+          runAsUser: 65534
         volumeMounts:
         - mountPath: /tmp
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -70,8 +70,8 @@
             - ALL
           readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 65534
           seccompProfile:
             type: RuntimeDefault
-          runAsNonRoot: true
-          runAsUser: 65534
       - args:
         - --health-probe-bind-address=:8081
@@ -114,8 +114,8 @@
             - ALL
           readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 65534
           seccompProfile:
             type: RuntimeDefault
-          runAsNonRoot: true
-          runAsUser: 65534
         volumeMounts:
         - mountPath: /tmp
```
</details>

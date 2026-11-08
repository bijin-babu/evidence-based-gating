# case_039 · Deployment `istio-citadel`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop converged_stable; file changed: True; no scanner worse: False |
| v2 (+ preservation, standard level) | **DEFER** | P1 changed outside security settings: $.apiVersion<br>P1 namespace changed: $.metadata.namespace<br>P1 selector changed: $.spec.selector<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 19 | 1 |
| kics | 22 | 5 |
| kubescape | 0 | 11 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 41 | checkov 19, kics 22, kubescape 0 | False |
| 1 | 20 | checkov 3, kics 6, kubescape 11 | True |
| 2 | 17 | checkov 1, kics 5, kubescape 11 | True |
| 3 | 17 | checkov 1, kics 5, kubescape 11 | False |

## What changed

| Path | Type |
|---|---|
| `$.apiVersion` | ⚠️ **not a security setting – blocks gate v2** |
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.selector` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests.memory` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -1,42 +1,52 @@
-apiVersion: extensions/v1beta1
+apiVersion: apps/v1
 kind: Deployment
 metadata:
-  name: istio-citadel
-  namespace: default
   labels:
     app: security
+    chart: security-1.1.0
+    heritage: Helm
     istio: citadel
-    chart: security-1.1.0
     release: my-istio
     version: 1.1.0
-    heritage: Helm
+  name: istio-citadel
+  namespace: istio-system
 spec:
   replicas: 1
+  selector:
+    matchLabels:
+      istio: citadel
   template:
     metadata:
+      annotations:
+        scheduler.alpha.kubernetes.io/critical-pod: ''
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
+        sidecar.istio.io/inject: 'false'
       labels:
         istio: citadel
-      annotations:
-        sidecar.istio.io/inject: 'false'
-        scheduler.alpha.kubernetes.io/critical-pod: ''
     spec:
-      serviceAccountName: istio-citadel-service-account
-      containers:
-      - name: citadel
-        image: gcr.io/istio-release/citadel:release-1.0-latest-daily
-        imagePullPolicy: IfNotPresent
-        args:
-        - --append-dns-names=true
-        - --grpc-port=8060
-        - --grpc-hostname=citadel
-        - --citadel-storage-namespace=default
-        - --custom-dns-names=istio-pilot-service-account.default:istio-pilot.default
-        - --self-signed-ca=true
-        - --identity-domain=cluster.local
-        resources:
-          requests:
-            cpu: 10m
       affinity:
         nodeAffinity:
+          preferredDuringSchedulingIgnoredDuringExecution:
+          - preference:
+              matchExpressions:
+              - key: beta.kubernetes.io/arch
+                operator: In
+                values:
+                - amd64
+            weight: 2
+          - preference:
+              matchExpressions:
+              - key: beta.kubernetes.io/arch
+                operator: In
+                values:
+                - ppc64le
+            weight: 2
+          - preference:
+              matchExpressions:
+              - key: beta.kubernetes.io/arch
+                operator: In
+                values:
+                - s390x
+            weight: 2
           requiredDuringSchedulingIgnoredDuringExecution:
             nodeSelectorTerms:
@@ -48,24 +58,47 @@
                 - ppc64le
                 - s390x
-          preferredDuringSchedulingIgnoredDuringExecution:
-          - weight: 2
-            preference:
-              matchExpressions:
-              - key: beta.kubernetes.io/arch
-                operator: In
-                values:
-                - amd64
-          - weight: 2
-            preference:
-              matchExpressions:
-              - key: beta.kubernetes.io/arch
-                operator: In
-                values:
-                - ppc64le
-          - weight: 2
-            preference:
-              matchExpressions:
-              - key: beta.kubernetes.io/arch
-                operator: In
-                values:
-                - s390x
+      automountServiceAccountToken: false
+      containers:
+      - args:
+        - --append-dns-names=true
+        - --grpc-port=8060
+        - --grpc-hostname=citadel
+        - --citadel-storage-namespace=default
+        - --custom-dns-names=istio-pilot-service-account.default:istio-pilot.default
+        - --self-signed-ca=true
+        - --identity-domain=cluster.local
+        image: gcr.io/istio-release/citadel:release-1.0-latest-daily@sha256:<image-digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8060
+          initialDelaySeconds: 10
+          periodSeconds: 10
+        name: citadel
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8060
+          initialDelaySeconds: 10
+          periodSeconds: 10
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 10m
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
+        fsGroup: 2000
+        runAsNonRoot: true
+        runAsUser: 10000
+      serviceAccountName: istio-citadel-service-account
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -1,42 +1,52 @@
-apiVersion: extensions/v1beta1
+apiVersion: apps/v1
 kind: Deployment
 metadata:
-  name: istio-citadel
-  namespace: default
   labels:
     app: security
+    chart: security-1.1.0
+    heritage: Helm
     istio: citadel
-    chart: security-1.1.0
     release: my-istio
     version: 1.1.0
-    heritage: Helm
+  name: istio-citadel
+  namespace: istio-system
 spec:
   replicas: 1
+  selector:
+    matchLabels:
+      istio: citadel
   template:
     metadata:
+      annotations:
+        scheduler.alpha.kubernetes.io/critical-pod: ''
+        sidecar.istio.io/inject: 'false'
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         istio: citadel
-      annotations:
-        sidecar.istio.io/inject: 'false'
-        scheduler.alpha.kubernetes.io/critical-pod: ''
     spec:
-      serviceAccountName: istio-citadel-service-account
-      containers:
-      - name: citadel
-        image: gcr.io/istio-release/citadel:release-1.0-latest-daily
-        imagePullPolicy: IfNotPresent
-        args:
-        - --append-dns-names=true
-        - --grpc-port=8060
-        - --grpc-hostname=citadel
-        - --citadel-storage-namespace=default
-        - --custom-dns-names=istio-pilot-service-account.default:istio-pilot.default
-        - --self-signed-ca=true
-        - --identity-domain=cluster.local
-        resources:
-          requests:
-            cpu: 10m
       affinity:
         nodeAffinity:
+          preferredDuringSchedulingIgnoredDuringExecution:
+          - preference:
+              matchExpressions:
+              - key: beta.kubernetes.io/arch
+                operator: In
+                values:
+                - amd64
+            weight: 2
+          - preference:
+              matchExpressions:
+              - key: beta.kubernetes.io/arch
+                operator: In
+                values:
+                - ppc64le
+            weight: 2
+          - preference:
+              matchExpressions:
+              - key: beta.kubernetes.io/arch
+                operator: In
+                values:
+                - s390x
+            weight: 2
           requiredDuringSchedulingIgnoredDuringExecution:
             nodeSelectorTerms:
@@ -48,24 +58,43 @@
                 - ppc64le
                 - s390x
-          preferredDuringSchedulingIgnoredDuringExecution:
-          - weight: 2
-            preference:
-              matchExpressions:
-              - key: beta.kubernetes.io/arch
-                operator: In
-                values:
-                - amd64
-          - weight: 2
-            preference:
-              matchExpressions:
-              - key: beta.kubernetes.io/arch
-                operator: In
-                values:
-                - ppc64le
-          - weight: 2
-            preference:
-              matchExpressions:
-              - key: beta.kubernetes.io/arch
-                operator: In
-                values:
-                - s390x
+      containers:
+      - args:
+        - --append-dns-names=true
+        - --grpc-port=8060
+        - --grpc-hostname=citadel
+        - --citadel-storage-namespace=default
+        - --custom-dns-names=istio-pilot-service-account.default:istio-pilot.default
+        - --self-signed-ca=true
+        - --identity-domain=cluster.local
+        image: gcr.io/istio-release/citadel:release-1.0-latest-daily@sha256:<image-digest>
+        imagePullPolicy: Always
+        name: citadel
+        resources:
+          requests:
+            cpu: 10m
+            memory: 128Mi
+          limits:
+            cpu: 500m
+            memory: 512Mi
+        securityContext:
+          runAsUser: 1000
+          runAsNonRoot: true
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8060
+          initialDelaySeconds: 10
+          periodSeconds: 10
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8060
+          initialDelaySeconds: 10
+          periodSeconds: 10
+      serviceAccountName: istio-citadel-service-account
+      automountServiceAccountToken: false
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -20,9 +20,13 @@
       annotations:
         scheduler.alpha.kubernetes.io/critical-pod: ''
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
         sidecar.istio.io/inject: 'false'
-        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         istio: citadel
     spec:
+      securityContext:
+        runAsUser: 10000
+        runAsNonRoot: true
+        fsGroup: 2000
       affinity:
         nodeAffinity:
@@ -58,4 +62,5 @@
                 - ppc64le
                 - s390x
+      automountServiceAccountToken: false
       containers:
       - args:
@@ -69,20 +74,11 @@
         image: gcr.io/istio-release/citadel:release-1.0-latest-daily@sha256:<image-digest>
         imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8060
+          initialDelaySeconds: 10
+          periodSeconds: 10
         name: citadel
-        resources:
-          requests:
-            cpu: 10m
-            memory: 128Mi
-          limits:
-            cpu: 500m
-            memory: 512Mi
-        securityContext:
-          runAsUser: 1000
-          runAsNonRoot: true
-          allowPrivilegeEscalation: false
-          capabilities:
-            drop:
-            - ALL
-          readOnlyRootFilesystem: true
         readinessProbe:
           httpGet:
@@ -91,10 +87,18 @@
           initialDelaySeconds: 10
           periodSeconds: 10
-        livenessProbe:
-          httpGet:
-            path: /healthz
-            port: 8060
-          initialDelaySeconds: 10
-          periodSeconds: 10
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 10m
+            memory: 128Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
       serviceAccountName: istio-citadel-service-account
-      automountServiceAccountToken: false
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -25,8 +25,4 @@
         istio: citadel
     spec:
-      securityContext:
-        runAsUser: 10000
-        runAsNonRoot: true
-        fsGroup: 2000
       affinity:
         nodeAffinity:
@@ -102,3 +98,7 @@
           runAsNonRoot: true
           runAsUser: 10000
+      securityContext:
+        fsGroup: 2000
+        runAsNonRoot: true
+        runAsUser: 10000
       serviceAccountName: istio-citadel-service-account
```
</details>

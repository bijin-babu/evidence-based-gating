# case_039 · Deployment `istio-citadel`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop converged_stable; file changed: True; no scanner worse: False |
| v2 (+ preservation, standard level) | **DEFER** | P1 changed outside security settings: $.apiVersion, $.spec.template.spec.affinity.nodeAffinity.preferredDuringSchedulingIgnoredDuringExecution[0].preference.weight (+5 more)<br>P1 namespace changed: $.metadata.namespace<br>P1 labels changed: $.spec.template.metadata.labels.app<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 19 | 1 |
| kics | 22 | 3 |
| kubescape | 0 | 7 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 41 | checkov 19, kics 22, kubescape 0 | False |
| 1 | 14 | checkov 1, kics 4, kubescape 9 | True |
| 2 | 11 | checkov 1, kics 3, kubescape 7 | True |
| 3 | 11 | checkov 1, kics 3, kubescape 7 | False |

## What changed

| Path | Type |
|---|---|
| `$.apiVersion` | ⚠️ **not a security setting – blocks gate v2** |
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations.container.apparmor.security.beta.kubernetes.io/citadel` | security setting |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.metadata.labels.app` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.affinity.nodeAffinity.preferredDuringSchedulingIgnoredDuringExecution[0].preference.weight` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.affinity.nodeAffinity.preferredDuringSchedulingIgnoredDuringExecution[0].weight` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.affinity.nodeAffinity.preferredDuringSchedulingIgnoredDuringExecution[1].preference.weight` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.affinity.nodeAffinity.preferredDuringSchedulingIgnoredDuringExecution[1].weight` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.affinity.nodeAffinity.preferredDuringSchedulingIgnoredDuringExecution[2].preference.weight` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.affinity.nodeAffinity.preferredDuringSchedulingIgnoredDuringExecution[2].weight` | ⚠️ **not a security setting – blocks gate v2** |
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
@@ -1,42 +1,51 @@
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
   template:
     metadata:
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/citadel: runtime/default
+        scheduler.alpha.kubernetes.io/critical-pod: ''
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
+        sidecar.istio.io/inject: 'false'
       labels:
+        app: istio-citadel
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
+              weight: 2
+          - preference:
+              matchExpressions:
+              - key: beta.kubernetes.io/arch
+                operator: In
+                values:
+                - ppc64le
+              weight: 2
+          - preference:
+              matchExpressions:
+              - key: beta.kubernetes.io/arch
+                operator: In
+                values:
+                - s390x
+              weight: 2
           requiredDuringSchedulingIgnoredDuringExecution:
             nodeSelectorTerms:
@@ -48,24 +57,50 @@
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
+        image: gcr.io/istio-release/citadel:release-1.0-latest-daily@sha256:<image_digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8060
+          initialDelaySeconds: 15
+          periodSeconds: 20
+        name: citadel
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8060
+          initialDelaySeconds: 5
+          periodSeconds: 10
+        resources:
+          limits:
+            cpu: 500m
+            memory: 256Mi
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
+          runAsUser: 10001
+      securityContext:
+        fsGroup: 10001
+        runAsGroup: 10001
+        runAsNonRoot: true
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: istio-citadel-service-account
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -1,42 +1,49 @@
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
+              weight: 2
+          - preference:
+              matchExpressions:
+              - key: beta.kubernetes.io/arch
+                operator: In
+                values:
+                - ppc64le
+              weight: 2
+          - preference:
+              matchExpressions:
+              - key: beta.kubernetes.io/arch
+                operator: In
+                values:
+                - s390x
+              weight: 2
           requiredDuringSchedulingIgnoredDuringExecution:
             nodeSelectorTerms:
@@ -48,24 +55,46 @@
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
+        image: gcr.io/istio-release/citadel:release-1.0-latest-daily@sha256:<image_digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8060
+          initialDelaySeconds: 15
+          periodSeconds: 20
+        name: citadel
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8060
+          initialDelaySeconds: 5
+          periodSeconds: 10
+        resources:
+          limits:
+            cpu: 500m
+            memory: 256Mi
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
+          runAsUser: 10001
+      securityContext:
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: istio-citadel-service-account
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -16,8 +16,10 @@
     metadata:
       annotations:
+        container.apparmor.security.beta.kubernetes.io/citadel: runtime/default
         scheduler.alpha.kubernetes.io/critical-pod: ''
         seccomp.security.alpha.kubernetes.io/pod: runtime/default
         sidecar.istio.io/inject: 'false'
       labels:
+        app: istio-citadel
         istio: citadel
     spec:
@@ -96,4 +98,8 @@
           runAsUser: 10001
       securityContext:
+        fsGroup: 10001
+        runAsGroup: 10001
+        runAsNonRoot: true
+        runAsUser: 10001
         seccompProfile:
           type: RuntimeDefault
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>

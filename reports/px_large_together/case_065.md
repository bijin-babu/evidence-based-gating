# case_065 · Deployment `istio-sidecar-injector`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: False |
| v2 (+ preservation, standard level) | **DEFER** | P1 changed outside security settings: $.apiVersion, $.spec.template.spec.affinity.nodeAffinity.preferredDuringSchedulingIgnoredDuringExecution[0].preference.weight (+5 more)<br>P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 17 | 1 |
| kics | 20 | 4 |
| kubescape | 0 | 9 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 37 | checkov 17, kics 20, kubescape 0 | False |
| 1 | 21 | checkov 4, kics 6, kubescape 11 | True |
| 2 | 17 | checkov 1, kics 5, kubescape 11 | True |
| 3 | 14 | checkov 1, kics 4, kubescape 9 | True |

## What changed

| Path | Type |
|---|---|
| `$.apiVersion` | ⚠️ **not a security setting – blocks gate v2** |
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.affinity.nodeAffinity.preferredDuringSchedulingIgnoredDuringExecution[0].preference.weight` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.affinity.nodeAffinity.preferredDuringSchedulingIgnoredDuringExecution[0].weight` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.affinity.nodeAffinity.preferredDuringSchedulingIgnoredDuringExecution[1].preference.weight` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.affinity.nodeAffinity.preferredDuringSchedulingIgnoredDuringExecution[1].weight` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.affinity.nodeAffinity.preferredDuringSchedulingIgnoredDuringExecution[2].preference.weight` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.affinity.nodeAffinity.preferredDuringSchedulingIgnoredDuringExecution[2].weight` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests.memory` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -1,30 +1,61 @@
-apiVersion: extensions/v1beta1
+apiVersion: apps/v1
 kind: Deployment
 metadata:
-  name: istio-sidecar-injector
-  namespace: default
   labels:
     app: sidecarInjectorWebhook
+    chart: sidecarInjectorWebhook-1.1.0
+    heritage: Helm
     istio: sidecar-injector
-    chart: sidecarInjectorWebhook-1.1.0
     release: my-istio
     version: 1.1.0
-    heritage: Helm
+  name: istio-sidecar-injector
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
         istio: sidecar-injector
-      annotations:
-        sidecar.istio.io/inject: 'false'
-        scheduler.alpha.kubernetes.io/critical-pod: ''
     spec:
-      serviceAccountName: istio-sidecar-injector-service-account
+      affinity:
+        nodeAffinity:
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
+          requiredDuringSchedulingIgnoredDuringExecution:
+            nodeSelectorTerms:
+            - matchExpressions:
+              - key: beta.kubernetes.io/arch
+                operator: In
+                values:
+                - amd64
+                - ppc64le
+                - s390x
+      automountServiceAccountToken: false
       containers:
-      - name: sidecar-injector-webhook
-        image: gcr.io/istio-release/sidecar_injector:release-1.0-latest-daily
-        imagePullPolicy: IfNotPresent
-        args:
+      - args:
         - --caCertFile=/etc/istio/certs/root-cert.pem
         - --tlsCertFile=/etc/istio/certs/cert-chain.pem
@@ -34,14 +65,6 @@
         - --healthCheckInterval=2s
         - --healthCheckFile=/health
-        volumeMounts:
-        - name: config-volume
-          mountPath: /etc/istio/config
-          readOnly: true
-        - name: certs
-          mountPath: /etc/istio/certs
-          readOnly: true
-        - name: inject-config
-          mountPath: /etc/istio/inject
-          readOnly: true
+        image: gcr.io/istio-release/sidecar_injector@sha256:<DIGEST>
+        imagePullPolicy: Always
         livenessProbe:
           exec:
@@ -53,4 +76,5 @@
           initialDelaySeconds: 4
           periodSeconds: 4
+        name: sidecar-injector-webhook
         readinessProbe:
           exec:
@@ -63,50 +87,45 @@
           periodSeconds: 4
         resources:
+          limits:
+            cpu: 100m
+            memory: 100Mi
           requests:
             cpu: 10m
+            memory: 50Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+        volumeMounts:
+        - mountPath: /etc/istio/config
+          name: config-volume
+          readOnly: true
+        - mountPath: /etc/istio/certs
+          name: certs
+          readOnly: true
+        - mountPath: /etc/istio/inject
+          name: inject-config
+          readOnly: true
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: istio-sidecar-injector-service-account
       volumes:
-      - name: config-volume
-        configMap:
+      - configMap:
           name: istio
+        name: config-volume
       - name: certs
         secret:
           secretName: istio.istio-sidecar-injector-service-account
-      - name: inject-config
-        configMap:
-          name: istio-sidecar-injector
+      - configMap:
           items:
           - key: config
             path: config
-      affinity:
-        nodeAffinity:
-          requiredDuringSchedulingIgnoredDuringExecution:
-            nodeSelectorTerms:
-            - matchExpressions:
-              - key: beta.kubernetes.io/arch
-                operator: In
-                values:
-                - amd64
-                - ppc64le
-                - s390x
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
+          name: istio-sidecar-injector
+        name: inject-config
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -1,30 +1,59 @@
-apiVersion: extensions/v1beta1
+apiVersion: apps/v1
 kind: Deployment
 metadata:
-  name: istio-sidecar-injector
-  namespace: default
   labels:
     app: sidecarInjectorWebhook
+    chart: sidecarInjectorWebhook-1.1.0
+    heritage: Helm
     istio: sidecar-injector
-    chart: sidecarInjectorWebhook-1.1.0
     release: my-istio
     version: 1.1.0
-    heritage: Helm
+  name: istio-sidecar-injector
+  namespace: istio-system
 spec:
   replicas: 1
   template:
     metadata:
+      annotations:
+        scheduler.alpha.kubernetes.io/critical-pod: ''
+        sidecar.istio.io/inject: 'false'
       labels:
         istio: sidecar-injector
-      annotations:
-        sidecar.istio.io/inject: 'false'
-        scheduler.alpha.kubernetes.io/critical-pod: ''
     spec:
-      serviceAccountName: istio-sidecar-injector-service-account
+      affinity:
+        nodeAffinity:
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
+          requiredDuringSchedulingIgnoredDuringExecution:
+            nodeSelectorTerms:
+            - matchExpressions:
+              - key: beta.kubernetes.io/arch
+                operator: In
+                values:
+                - amd64
+                - ppc64le
+                - s390x
       containers:
-      - name: sidecar-injector-webhook
-        image: gcr.io/istio-release/sidecar_injector:release-1.0-latest-daily
-        imagePullPolicy: IfNotPresent
-        args:
+      - args:
         - --caCertFile=/etc/istio/certs/root-cert.pem
         - --tlsCertFile=/etc/istio/certs/cert-chain.pem
@@ -34,14 +63,6 @@
         - --healthCheckInterval=2s
         - --healthCheckFile=/health
-        volumeMounts:
-        - name: config-volume
-          mountPath: /etc/istio/config
-          readOnly: true
-        - name: certs
-          mountPath: /etc/istio/certs
-          readOnly: true
-        - name: inject-config
-          mountPath: /etc/istio/inject
-          readOnly: true
+        image: gcr.io/istio-release/sidecar_injector@sha256:<DIGEST>
+        imagePullPolicy: Always
         livenessProbe:
           exec:
@@ -53,4 +74,5 @@
           initialDelaySeconds: 4
           periodSeconds: 4
+        name: sidecar-injector-webhook
         readinessProbe:
           exec:
@@ -65,48 +87,39 @@
           requests:
             cpu: 10m
+            memory: 50Mi
+          limits:
+            cpu: 100m
+            memory: 100Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
+          capabilities:
+            drop:
+            - ALL
+        volumeMounts:
+        - mountPath: /etc/istio/config
+          name: config-volume
+          readOnly: true
+        - mountPath: /etc/istio/certs
+          name: certs
+          readOnly: true
+        - mountPath: /etc/istio/inject
+          name: inject-config
+          readOnly: true
+      serviceAccountName: istio-sidecar-injector-service-account
+      automountServiceAccountToken: false
       volumes:
-      - name: config-volume
-        configMap:
+      - configMap:
           name: istio
+        name: config-volume
       - name: certs
         secret:
           secretName: istio.istio-sidecar-injector-service-account
-      - name: inject-config
-        configMap:
-          name: istio-sidecar-injector
+      - configMap:
           items:
           - key: config
             path: config
-      affinity:
-        nodeAffinity:
-          requiredDuringSchedulingIgnoredDuringExecution:
-            nodeSelectorTerms:
-            - matchExpressions:
-              - key: beta.kubernetes.io/arch
-                operator: In
-                values:
-                - amd64
-                - ppc64le
-                - s390x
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
+          name: istio-sidecar-injector
+        name: inject-config
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -18,4 +18,5 @@
         scheduler.alpha.kubernetes.io/critical-pod: ''
         sidecar.istio.io/inject: 'false'
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         istio: sidecar-injector
@@ -54,4 +55,8 @@
                 - ppc64le
                 - s390x
+      automountServiceAccountToken: false
+      securityContext:
+        runAsUser: 10000
+        runAsNonRoot: true
       containers:
       - args:
@@ -85,18 +90,18 @@
           periodSeconds: 4
         resources:
+          limits:
+            cpu: 100m
+            memory: 100Mi
           requests:
             cpu: 10m
             memory: 50Mi
-          limits:
-            cpu: 100m
-            memory: 100Mi
         securityContext:
           allowPrivilegeEscalation: false
-          readOnlyRootFilesystem: true
-          runAsNonRoot: true
-          runAsUser: 1000
           capabilities:
             drop:
             - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /etc/istio/config
@@ -110,5 +115,4 @@
           readOnly: true
       serviceAccountName: istio-sidecar-injector-service-account
-      automountServiceAccountToken: false
       volumes:
       - configMap:
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -17,6 +17,6 @@
       annotations:
         scheduler.alpha.kubernetes.io/critical-pod: ''
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
         sidecar.istio.io/inject: 'false'
-        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         istio: sidecar-injector
@@ -56,7 +56,4 @@
                 - s390x
       automountServiceAccountToken: false
-      securityContext:
-        runAsUser: 10000
-        runAsNonRoot: true
       containers:
       - args:
@@ -114,4 +111,9 @@
           name: inject-config
           readOnly: true
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccountName: istio-sidecar-injector-service-account
       volumes:
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
(no change)
```
</details>

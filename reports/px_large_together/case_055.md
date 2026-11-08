# case_055 · Deployment `my-metallb-controller`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 10 | 1 |
| kics | 13 | 4 |
| kubescape | 21 | 10 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 44 | checkov 10, kics 13, kubescape 21 | False |
| 1 | 15 | checkov 1, kics 4, kubescape 10 | True |
| 2 | 15 | checkov 1, kics 4, kubescape 10 | True |
| 3 | 15 | checkov 1, kics 4, kubescape 10 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,38 +2,33 @@
 kind: Deployment
 metadata:
+  labels:
+    app.kubernetes.io/component: controller
+    app.kubernetes.io/instance: my-metallb
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: metallb
+    app.kubernetes.io/version: v0.14.8
+    helm.sh/chart: metallb-0.14.8
   name: my-metallb-controller
-  namespace: default
-  labels:
-    helm.sh/chart: metallb-0.14.8
-    app.kubernetes.io/name: metallb
-    app.kubernetes.io/instance: my-metallb
-    app.kubernetes.io/version: v0.14.8
-    app.kubernetes.io/managed-by: Helm
-    app.kubernetes.io/component: controller
+  namespace: metallb-system
 spec:
+  selector:
+    matchLabels:
+      app.kubernetes.io/component: controller
+      app.kubernetes.io/instance: my-metallb
+      app.kubernetes.io/name: metallb
   strategy:
     type: RollingUpdate
-  selector:
-    matchLabels:
-      app.kubernetes.io/name: metallb
-      app.kubernetes.io/instance: my-metallb
-      app.kubernetes.io/component: controller
   template:
     metadata:
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
+        app.kubernetes.io/component: controller
+        app.kubernetes.io/instance: my-metallb
         app.kubernetes.io/name: metallb
-        app.kubernetes.io/instance: my-metallb
-        app.kubernetes.io/component: controller
     spec:
-      serviceAccountName: my-metallb-controller
-      terminationGracePeriodSeconds: 0
-      securityContext:
-        fsGroup: 65534
-        runAsNonRoot: true
-        runAsUser: 65534
+      automountServiceAccountToken: false
       containers:
-      - name: controller
-        image: quay.io/metallb/controller:v0.14.8
-        args:
+      - args:
         - --port=7472
         - --log-level=info
@@ -46,15 +41,8 @@
         - name: METALLB_BGP_TYPE
           value: frr
-        ports:
-        - name: monitoring
-          containerPort: 7472
-        - containerPort: 9443
-          name: webhook-server
-          protocol: TCP
-        volumeMounts:
-        - mountPath: /tmp/k8s-webhook-server/serving-certs
-          name: cert
-          readOnly: true
+        image: quay.io/metallb/controller@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
         livenessProbe:
+          failureThreshold: 3
           httpGet:
             path: /metrics
@@ -62,8 +50,15 @@
           initialDelaySeconds: 10
           periodSeconds: 10
+          successThreshold: 1
           timeoutSeconds: 1
-          successThreshold: 1
+        name: controller
+        ports:
+        - containerPort: 7472
+          name: monitoring
+        - containerPort: 9443
+          name: webhook-server
+          protocol: TCP
+        readinessProbe:
           failureThreshold: 3
-        readinessProbe:
           httpGet:
             path: /metrics
@@ -71,15 +66,33 @@
           initialDelaySeconds: 10
           periodSeconds: 10
+          successThreshold: 1
           timeoutSeconds: 1
-          successThreshold: 1
-          failureThreshold: 3
+        resources:
+          limits:
+            cpu: 500m
+            memory: 256Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
         securityContext:
           allowPrivilegeEscalation: false
-          readOnlyRootFilesystem: true
           capabilities:
             drop:
             - ALL
+          readOnlyRootFilesystem: true
+          seccompProfile:
+            type: RuntimeDefault
+        volumeMounts:
+        - mountPath: /tmp/k8s-webhook-server/serving-certs
+          name: cert
+          readOnly: true
       nodeSelector:
         kubernetes.io/os: linux
+      securityContext:
+        fsGroup: 65534
+        runAsNonRoot: true
+        runAsUser: 65534
+      serviceAccountName: my-metallb-controller
+      terminationGracePeriodSeconds: 0
       volumes:
       - name: cert
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,38 +2,32 @@
 kind: Deployment
 metadata:
+  labels:
+    app.kubernetes.io/component: controller
+    app.kubernetes.io/instance: my-metallb
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: metallb
+    app.kubernetes.io/version: v0.14.8
+    helm.sh/chart: metallb-0.14.8
   name: my-metallb-controller
-  namespace: default
-  labels:
-    helm.sh/chart: metallb-0.14.8
-    app.kubernetes.io/name: metallb
-    app.kubernetes.io/instance: my-metallb
-    app.kubernetes.io/version: v0.14.8
-    app.kubernetes.io/managed-by: Helm
-    app.kubernetes.io/component: controller
+  namespace: metallb-system
 spec:
+  selector:
+    matchLabels:
+      app.kubernetes.io/component: controller
+      app.kubernetes.io/instance: my-metallb
+      app.kubernetes.io/name: metallb
   strategy:
     type: RollingUpdate
-  selector:
-    matchLabels:
-      app.kubernetes.io/name: metallb
-      app.kubernetes.io/instance: my-metallb
-      app.kubernetes.io/component: controller
   template:
     metadata:
       labels:
+        app.kubernetes.io/component: controller
+        app.kubernetes.io/instance: my-metallb
         app.kubernetes.io/name: metallb
-        app.kubernetes.io/instance: my-metallb
-        app.kubernetes.io/component: controller
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
-      serviceAccountName: my-metallb-controller
-      terminationGracePeriodSeconds: 0
-      securityContext:
-        fsGroup: 65534
-        runAsNonRoot: true
-        runAsUser: 65534
       containers:
-      - name: controller
-        image: quay.io/metallb/controller:v0.14.8
-        args:
+      - args:
         - --port=7472
         - --log-level=info
@@ -46,15 +40,8 @@
         - name: METALLB_BGP_TYPE
           value: frr
-        ports:
-        - name: monitoring
-          containerPort: 7472
-        - containerPort: 9443
-          name: webhook-server
-          protocol: TCP
-        volumeMounts:
-        - mountPath: /tmp/k8s-webhook-server/serving-certs
-          name: cert
-          readOnly: true
+        image: quay.io/metallb/controller@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
         livenessProbe:
+          failureThreshold: 3
           httpGet:
             path: /metrics
@@ -62,8 +49,15 @@
           initialDelaySeconds: 10
           periodSeconds: 10
+          successThreshold: 1
           timeoutSeconds: 1
-          successThreshold: 1
+        name: controller
+        ports:
+        - containerPort: 7472
+          name: monitoring
+        - containerPort: 9443
+          name: webhook-server
+          protocol: TCP
+        readinessProbe:
           failureThreshold: 3
-        readinessProbe:
           httpGet:
             path: /metrics
@@ -71,15 +65,33 @@
           initialDelaySeconds: 10
           periodSeconds: 10
+          successThreshold: 1
           timeoutSeconds: 1
-          successThreshold: 1
-          failureThreshold: 3
         securityContext:
           allowPrivilegeEscalation: false
-          readOnlyRootFilesystem: true
           capabilities:
             drop:
             - ALL
+          readOnlyRootFilesystem: true
+          seccompProfile:
+            type: RuntimeDefault
+        volumeMounts:
+        - mountPath: /tmp/k8s-webhook-server/serving-certs
+          name: cert
+          readOnly: true
+        resources:
+          requests:
+            cpu: 100m
+            memory: 128Mi
+          limits:
+            cpu: 500m
+            memory: 256Mi
       nodeSelector:
         kubernetes.io/os: linux
+      securityContext:
+        fsGroup: 65534
+        runAsNonRoot: true
+        runAsUser: 65534
+      serviceAccountName: my-metallb-controller
+      terminationGracePeriodSeconds: 0
       volumes:
       - name: cert
@@ -87,2 +99,3 @@
           defaultMode: 420
           secretName: metallb-webhook-cert
+      automountServiceAccountToken: false
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -21,11 +21,13 @@
   template:
     metadata:
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
+        container.security.kubernetes.io/<container_name>: <apparmor_profile>
       labels:
         app.kubernetes.io/component: controller
         app.kubernetes.io/instance: my-metallb
         app.kubernetes.io/name: metallb
-      annotations:
-        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
+      automountServiceAccountToken: false
       containers:
       - args:
@@ -67,4 +69,11 @@
           successThreshold: 1
           timeoutSeconds: 1
+        resources:
+          limits:
+            cpu: 500m
+            memory: 256Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -79,11 +88,4 @@
           name: cert
           readOnly: true
-        resources:
-          requests:
-            cpu: 100m
-            memory: 128Mi
-          limits:
-            cpu: 500m
-            memory: 256Mi
       nodeSelector:
         kubernetes.io/os: linux
@@ -99,3 +101,2 @@
           defaultMode: 420
           secretName: metallb-webhook-cert
-      automountServiceAccountToken: false
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -23,5 +23,4 @@
       annotations:
         seccomp.security.alpha.kubernetes.io/pod: runtime/default
-        container.security.kubernetes.io/<container_name>: <apparmor_profile>
       labels:
         app.kubernetes.io/component: controller
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -23,4 +23,5 @@
       annotations:
         seccomp.security.alpha.kubernetes.io/pod: runtime/default
+        container.apparmor.security.beta.kubernetes.io/controller: runtime/default
       labels:
         app.kubernetes.io/component: controller
```
</details>

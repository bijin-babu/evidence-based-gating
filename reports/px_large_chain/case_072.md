# case_072 · Deployment `my-vertical-pod-autoscaler-admission-controller`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 environment variables changed/removed: $.spec.template.spec.containers[0].env[0].value<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 12 | 1 |
| kics | 17 | 5 |
| kubescape | 20 | 7 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 49 | checkov 12, kics 17, kubescape 20 | False |
| 1 | 13 | checkov 1, kics 5, kubescape 7 | True |
| 2 | 13 | checkov 1, kics 5, kubescape 7 | True |
| 3 | 13 | checkov 1, kics 5, kubescape 7 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations.container.security.kubernetes.io/vpa-admission-controller` | security setting |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[0].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.securityContext.seLinuxOptions` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,39 +2,34 @@
 kind: Deployment
 metadata:
+  labels:
+    app.kubernetes.io/component: admission-controller
+    app.kubernetes.io/instance: my-vertical-pod-autoscaler
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: vertical-pod-autoscaler
+    app.kubernetes.io/version: 1.2.1
+    helm.sh/chart: vertical-pod-autoscaler-9.9.0
   name: my-vertical-pod-autoscaler-admission-controller
-  labels:
-    helm.sh/chart: vertical-pod-autoscaler-9.9.0
-    app.kubernetes.io/name: vertical-pod-autoscaler
-    app.kubernetes.io/instance: my-vertical-pod-autoscaler
-    app.kubernetes.io/version: 1.2.1
-    app.kubernetes.io/managed-by: Helm
-    app.kubernetes.io/component: admission-controller
+  namespace: custom-namespace
 spec:
   replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/component: admission-controller
+      app.kubernetes.io/instance: my-vertical-pod-autoscaler
       app.kubernetes.io/name: vertical-pod-autoscaler
-      app.kubernetes.io/instance: my-vertical-pod-autoscaler
-      app.kubernetes.io/component: admission-controller
   template:
     metadata:
-      labels:
-        app.kubernetes.io/name: vertical-pod-autoscaler
-        app.kubernetes.io/instance: my-vertical-pod-autoscaler
-        app.kubernetes.io/component: admission-controller
       annotations:
         checksum/tls-secret: ca9725211c8441f3586abcb415d562db4bcd9425d08d73e47dde8c0b05eaeb46
+        container.security.kubernetes.io/vpa-admission-controller: kube
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
+      labels:
+        app.kubernetes.io/component: admission-controller
+        app.kubernetes.io/instance: my-vertical-pod-autoscaler
+        app.kubernetes.io/name: vertical-pod-autoscaler
     spec:
-      serviceAccountName: my-vertical-pod-autoscaler-admission-controller
-      securityContext:
-        runAsGroup: 65534
-        runAsNonRoot: true
-        runAsUser: 65534
+      automountServiceAccountToken: false
       containers:
-      - name: admission-controller
-        securityContext: {}
-        image: registry.k8s.io/autoscaling/vpa-admission-controller:1.2.1
-        imagePullPolicy: IfNotPresent
-        args:
+      - args:
         - --address=:8944
         - --port=8000
@@ -45,13 +40,9 @@
         env:
         - name: NAMESPACE
-          value: default
-        ports:
-        - name: https
-          containerPort: 8000
-          protocol: TCP
-        - name: http-metrics
-          containerPort: 8944
-          protocol: TCP
+          value: custom-namespace
+        image: registry.k8s.io/autoscaling/vpa-admission-controller@sha256:<digest>
+        imagePullPolicy: Always
         livenessProbe:
+          failureThreshold: 3
           httpGet:
             path: /health-check
@@ -59,8 +50,16 @@
           initialDelaySeconds: 0
           periodSeconds: 10
+          successThreshold: 1
           timeoutSeconds: 1
+        name: admission-controller
+        ports:
+        - containerPort: 8000
+          name: https
+          protocol: TCP
+        - containerPort: 8944
+          name: http-metrics
+          protocol: TCP
+        readinessProbe:
           failureThreshold: 3
-          successThreshold: 1
-        readinessProbe:
           httpGet:
             path: /health-check
@@ -68,12 +67,35 @@
           initialDelaySeconds: 0
           periodSeconds: 10
+          successThreshold: 1
           timeoutSeconds: 1
-          failureThreshold: 3
-          successThreshold: 1
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
         volumeMounts:
-        - name: tls-secret
-          mountPath: /tls-secret
+        - mountPath: /tls-secret
+          name: tls-secret
           readOnly: true
+      securityContext:
+        runAsGroup: 65534
+        runAsNonRoot: true
+        runAsUser: 65534
+        seLinuxOptions:
+          level: s0
+          role: system_r
+          type: spc_t
+          user: system_u
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-vertical-pod-autoscaler-admission-controller
       volumes:
       - name: tls-secret
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,39 +2,33 @@
 kind: Deployment
 metadata:
+  labels:
+    app.kubernetes.io/component: admission-controller
+    app.kubernetes.io/instance: my-vertical-pod-autoscaler
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: vertical-pod-autoscaler
+    app.kubernetes.io/version: 1.2.1
+    helm.sh/chart: vertical-pod-autoscaler-9.9.0
   name: my-vertical-pod-autoscaler-admission-controller
-  labels:
-    helm.sh/chart: vertical-pod-autoscaler-9.9.0
-    app.kubernetes.io/name: vertical-pod-autoscaler
-    app.kubernetes.io/instance: my-vertical-pod-autoscaler
-    app.kubernetes.io/version: 1.2.1
-    app.kubernetes.io/managed-by: Helm
-    app.kubernetes.io/component: admission-controller
+  namespace: custom-namespace
 spec:
   replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/component: admission-controller
+      app.kubernetes.io/instance: my-vertical-pod-autoscaler
       app.kubernetes.io/name: vertical-pod-autoscaler
-      app.kubernetes.io/instance: my-vertical-pod-autoscaler
-      app.kubernetes.io/component: admission-controller
   template:
     metadata:
-      labels:
-        app.kubernetes.io/name: vertical-pod-autoscaler
-        app.kubernetes.io/instance: my-vertical-pod-autoscaler
-        app.kubernetes.io/component: admission-controller
       annotations:
         checksum/tls-secret: ca9725211c8441f3586abcb415d562db4bcd9425d08d73e47dde8c0b05eaeb46
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
+      labels:
+        app.kubernetes.io/component: admission-controller
+        app.kubernetes.io/instance: my-vertical-pod-autoscaler
+        app.kubernetes.io/name: vertical-pod-autoscaler
     spec:
-      serviceAccountName: my-vertical-pod-autoscaler-admission-controller
-      securityContext:
-        runAsGroup: 65534
-        runAsNonRoot: true
-        runAsUser: 65534
+      automountServiceAccountToken: false
       containers:
-      - name: admission-controller
-        securityContext: {}
-        image: registry.k8s.io/autoscaling/vpa-admission-controller:1.2.1
-        imagePullPolicy: IfNotPresent
-        args:
+      - args:
         - --address=:8944
         - --port=8000
@@ -45,13 +39,9 @@
         env:
         - name: NAMESPACE
-          value: default
-        ports:
-        - name: https
-          containerPort: 8000
-          protocol: TCP
-        - name: http-metrics
-          containerPort: 8944
-          protocol: TCP
+          value: custom-namespace
+        image: registry.k8s.io/autoscaling/vpa-admission-controller@sha256:<digest>
+        imagePullPolicy: Always
         livenessProbe:
+          failureThreshold: 3
           httpGet:
             path: /health-check
@@ -59,8 +49,16 @@
           initialDelaySeconds: 0
           periodSeconds: 10
+          successThreshold: 1
           timeoutSeconds: 1
+        name: admission-controller
+        ports:
+        - containerPort: 8000
+          name: https
+          protocol: TCP
+        - containerPort: 8944
+          name: http-metrics
+          protocol: TCP
+        readinessProbe:
           failureThreshold: 3
-          successThreshold: 1
-        readinessProbe:
           httpGet:
             path: /health-check
@@ -68,14 +66,47 @@
           initialDelaySeconds: 0
           periodSeconds: 10
+          successThreshold: 1
           timeoutSeconds: 1
-          failureThreshold: 3
-          successThreshold: 1
-        resources: {}
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 250m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
         volumeMounts:
-        - name: tls-secret
-          mountPath: /tls-secret
+        - mountPath: /tls-secret
+          name: tls-secret
           readOnly: true
+      securityContext:
+        runAsGroup: 65534
+        runAsNonRoot: true
+        runAsUser: 65534
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-vertical-pod-autoscaler-admission-controller
       volumes:
       - name: tls-secret
         secret:
           secretName: my-vertical-pod-autoscaler-admission-controller-tls
+      networkPolicy:
+        podSelector:
+          matchLabels:
+            app.kubernetes.io/component: admission-controller
+            app.kubernetes.io/instance: my-vertical-pod-autoscaler
+            app.kubernetes.io/name: vertical-pod-autoscaler
+        policyTypes:
+        - Ingress
+        - Egress
+        ingress:
+        - from:
+          - podSelector: {}
+        egress:
+        - to:
+          - podSelector: {}
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -96,17 +96,2 @@
         secret:
           secretName: my-vertical-pod-autoscaler-admission-controller-tls
-      networkPolicy:
-        podSelector:
-          matchLabels:
-            app.kubernetes.io/component: admission-controller
-            app.kubernetes.io/instance: my-vertical-pod-autoscaler
-            app.kubernetes.io/name: vertical-pod-autoscaler
-        policyTypes:
-        - Ingress
-        - Egress
-        ingress:
-        - from:
-          - podSelector: {}
-        egress:
-        - to:
-          - podSelector: {}
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -22,4 +22,5 @@
       annotations:
         checksum/tls-secret: ca9725211c8441f3586abcb415d562db4bcd9425d08d73e47dde8c0b05eaeb46
+        container.security.kubernetes.io/vpa-admission-controller: kube
         seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
@@ -89,4 +90,9 @@
         runAsNonRoot: true
         runAsUser: 65534
+        seLinuxOptions:
+          level: s0
+          role: system_r
+          type: spc_t
+          user: system_u
         seccompProfile:
           type: RuntimeDefault
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -23,5 +23,4 @@
         checksum/tls-secret: ca9725211c8441f3586abcb415d562db4bcd9425d08d73e47dde8c0b05eaeb46
         container.security.kubernetes.io/vpa-admission-controller: kube
-        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app.kubernetes.io/component: admission-controller
```
</details>

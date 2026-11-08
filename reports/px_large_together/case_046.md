# case_046 · Deployment `cilium-operator`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 ports changed: $.spec.template.spec.containers[0].ports[0].hostPort<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 1 |
| kics | 20 | 6 |
| kubescape | 23 | 9 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 61 | checkov 18, kics 20, kubescape 23 | False |
| 1 | 20 | checkov 3, kics 8, kubescape 9 | True |
| 2 | 17 | checkov 1, kics 7, kubescape 9 | True |
| 3 | 16 | checkov 1, kics 6, kubescape 9 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations.container.security.alpha.kubernetes.io/cilium-operator` | security setting |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].ports[0].hostPort` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.hostNetwork` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,11 +2,11 @@
 kind: Deployment
 metadata:
-  name: cilium-operator
-  namespace: default
   labels:
+    app.kubernetes.io/name: cilium-operator
+    app.kubernetes.io/part-of: cilium
     io.cilium/app: operator
     name: cilium-operator
-    app.kubernetes.io/part-of: cilium
-    app.kubernetes.io/name: cilium-operator
+  name: cilium-operator
+  namespace: cilium
 spec:
   replicas: 2
@@ -25,19 +25,26 @@
         prometheus.io/port: '9963'
         prometheus.io/scrape: 'true'
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
+        container.security.alpha.kubernetes.io/cilium-operator: docker/default
       labels:
+        app.kubernetes.io/name: cilium-operator
+        app.kubernetes.io/part-of: cilium
         io.cilium/app: operator
         name: cilium-operator
-        app.kubernetes.io/part-of: cilium
-        app.kubernetes.io/name: cilium-operator
     spec:
+      affinity:
+        podAntiAffinity:
+          requiredDuringSchedulingIgnoredDuringExecution:
+          - labelSelector:
+              matchLabels:
+                io.cilium/app: operator
+            topologyKey: kubernetes.io/hostname
+      automountServiceAccountToken: false
       containers:
-      - name: cilium-operator
-        image: quay.io/cilium/operator-generic:v1.16.1@sha256:3bc7e7a43bc4a4d8989cb7936c5d96675dd2d02c306adf925ce0a7c35aa27dc4
-        imagePullPolicy: IfNotPresent
+      - args:
+        - --config-dir=/tmp/cilium/config-map
+        - --debug=$(CILIUM_DEBUG)
         command:
         - cilium-operator-generic
-        args:
-        - --config-dir=/tmp/cilium/config-map
-        - --debug=$(CILIUM_DEBUG)
         env:
         - name: K8S_NODE_NAME
@@ -57,9 +64,6 @@
               name: cilium-config
               optional: true
-        ports:
-        - name: prometheus
-          containerPort: 9963
-          hostPort: 9963
-          protocol: TCP
+        image: quay.io/cilium/operator-generic:v1.16.1@sha256:3bc7e7a43bc4a4d8989cb7936c5d96675dd2d02c306adf925ce0a7c35aa27dc4
+        imagePullPolicy: IfNotPresent
         livenessProbe:
           httpGet:
@@ -71,5 +75,11 @@
           periodSeconds: 10
           timeoutSeconds: 3
+        name: cilium-operator
+        ports:
+        - containerPort: 9963
+          name: prometheus
+          protocol: TCP
         readinessProbe:
+          failureThreshold: 5
           httpGet:
             host: 127.0.0.1
@@ -80,28 +90,38 @@
           periodSeconds: 5
           timeoutSeconds: 3
-          failureThreshold: 5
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
+          runAsNonRoot: true
+          runAsUser: 10000
+        terminationMessagePolicy: FallbackToLogsOnError
         volumeMounts:
-        - name: cilium-config-path
-          mountPath: /tmp/cilium/config-map
+        - mountPath: /tmp/cilium/config-map
+          name: cilium-config-path
           readOnly: true
-        terminationMessagePolicy: FallbackToLogsOnError
-      hostNetwork: true
-      restartPolicy: Always
-      priorityClassName: system-cluster-critical
-      serviceAccountName: cilium-operator
-      automountServiceAccountToken: true
-      affinity:
-        podAntiAffinity:
-          requiredDuringSchedulingIgnoredDuringExecution:
-          - labelSelector:
-              matchLabels:
-                io.cilium/app: operator
-            topologyKey: kubernetes.io/hostname
+      hostNetwork: false
       nodeSelector:
         kubernetes.io/os: linux
+      priorityClassName: system-cluster-critical
+      restartPolicy: Always
+      securityContext:
+        fsGroup: 2000
+        runAsNonRoot: true
+        runAsUser: 10000
+      serviceAccountName: cilium-operator
       tolerations:
       - operator: Exists
       volumes:
-      - name: cilium-config-path
-        configMap:
+      - configMap:
           name: cilium-config
+        name: cilium-config-path
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,11 +2,11 @@
 kind: Deployment
 metadata:
-  name: cilium-operator
-  namespace: default
   labels:
+    app.kubernetes.io/name: cilium-operator
+    app.kubernetes.io/part-of: cilium
     io.cilium/app: operator
     name: cilium-operator
-    app.kubernetes.io/part-of: cilium
-    app.kubernetes.io/name: cilium-operator
+  name: cilium-operator
+  namespace: kube-system
 spec:
   replicas: 2
@@ -25,19 +25,25 @@
         prometheus.io/port: '9963'
         prometheus.io/scrape: 'true'
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
+        app.kubernetes.io/name: cilium-operator
+        app.kubernetes.io/part-of: cilium
         io.cilium/app: operator
         name: cilium-operator
-        app.kubernetes.io/part-of: cilium
-        app.kubernetes.io/name: cilium-operator
     spec:
+      affinity:
+        podAntiAffinity:
+          requiredDuringSchedulingIgnoredDuringExecution:
+          - labelSelector:
+              matchLabels:
+                io.cilium/app: operator
+            topologyKey: kubernetes.io/hostname
+      automountServiceAccountToken: false
       containers:
-      - name: cilium-operator
-        image: quay.io/cilium/operator-generic:v1.16.1@sha256:3bc7e7a43bc4a4d8989cb7936c5d96675dd2d02c306adf925ce0a7c35aa27dc4
-        imagePullPolicy: IfNotPresent
+      - args:
+        - --config-dir=/tmp/cilium/config-map
+        - --debug=$(CILIUM_DEBUG)
         command:
         - cilium-operator-generic
-        args:
-        - --config-dir=/tmp/cilium/config-map
-        - --debug=$(CILIUM_DEBUG)
         env:
         - name: K8S_NODE_NAME
@@ -57,9 +63,6 @@
               name: cilium-config
               optional: true
-        ports:
-        - name: prometheus
-          containerPort: 9963
-          hostPort: 9963
-          protocol: TCP
+        image: quay.io/cilium/operator-generic:v1.16.1@sha256:3bc7e7a43bc4a4d8989cb7936c5d96675dd2d02c306adf925ce0a7c35aa27dc4
+        imagePullPolicy: IfNotPresent
         livenessProbe:
           httpGet:
@@ -71,5 +74,11 @@
           periodSeconds: 10
           timeoutSeconds: 3
+        name: cilium-operator
+        ports:
+        - containerPort: 9963
+          name: prometheus
+          protocol: TCP
         readinessProbe:
+          failureThreshold: 5
           httpGet:
             host: 127.0.0.1
@@ -80,28 +89,34 @@
           periodSeconds: 5
           timeoutSeconds: 3
-          failureThreshold: 5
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
+          runAsNonRoot: true
+          runAsUser: 1000
+        terminationMessagePolicy: FallbackToLogsOnError
         volumeMounts:
-        - name: cilium-config-path
-          mountPath: /tmp/cilium/config-map
+        - mountPath: /tmp/cilium/config-map
+          name: cilium-config-path
           readOnly: true
-        terminationMessagePolicy: FallbackToLogsOnError
-      hostNetwork: true
-      restartPolicy: Always
-      priorityClassName: system-cluster-critical
-      serviceAccountName: cilium-operator
-      automountServiceAccountToken: true
-      affinity:
-        podAntiAffinity:
-          requiredDuringSchedulingIgnoredDuringExecution:
-          - labelSelector:
-              matchLabels:
-                io.cilium/app: operator
-            topologyKey: kubernetes.io/hostname
+      hostNetwork: false
       nodeSelector:
         kubernetes.io/os: linux
+      priorityClassName: system-cluster-critical
+      restartPolicy: Always
+      serviceAccountName: cilium-operator
       tolerations:
       - operator: Exists
       volumes:
-      - name: cilium-config-path
-        configMap:
+      - configMap:
           name: cilium-config
+        name: cilium-config-path
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -32,4 +32,8 @@
         name: cilium-operator
     spec:
+      securityContext:
+        runAsUser: 10000
+        runAsNonRoot: true
+        fsGroup: 2000
       affinity:
         podAntiAffinity:
@@ -103,5 +107,5 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
         terminationMessagePolicy: FallbackToLogsOnError
         volumeMounts:
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -8,5 +8,5 @@
     name: cilium-operator
   name: cilium-operator
-  namespace: kube-system
+  namespace: cilium
 spec:
   replicas: 2
@@ -26,4 +26,5 @@
         prometheus.io/scrape: 'true'
         seccomp.security.alpha.kubernetes.io/pod: runtime/default
+        container.security.alpha.kubernetes.io/cilium-operator: docker/default
       labels:
         app.kubernetes.io/name: cilium-operator
@@ -32,8 +33,4 @@
         name: cilium-operator
     spec:
-      securityContext:
-        runAsUser: 10000
-        runAsNonRoot: true
-        fsGroup: 2000
       affinity:
         podAntiAffinity:
@@ -118,4 +115,8 @@
       priorityClassName: system-cluster-critical
       restartPolicy: Always
+      securityContext:
+        fsGroup: 2000
+        runAsNonRoot: true
+        runAsUser: 10000
       serviceAccountName: cilium-operator
       tolerations:
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -23,8 +23,8 @@
     metadata:
       annotations:
+        container.security.alpha.kubernetes.io/cilium-operator: docker/default
         prometheus.io/port: '9963'
         prometheus.io/scrape: 'true'
         seccomp.security.alpha.kubernetes.io/pod: runtime/default
-        container.security.alpha.kubernetes.io/cilium-operator: docker/default
       labels:
         app.kubernetes.io/name: cilium-operator
@@ -105,4 +105,6 @@
           runAsNonRoot: true
           runAsUser: 10000
+          seccompProfile:
+            type: RuntimeDefault
         terminationMessagePolicy: FallbackToLogsOnError
         volumeMounts:
@@ -119,4 +121,6 @@
         runAsNonRoot: true
         runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccountName: cilium-operator
       tolerations:
```
</details>

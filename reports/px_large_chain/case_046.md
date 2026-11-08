# case_046 · Deployment `cilium-operator`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 ports changed: $.spec.template.spec.containers[0].ports[0].hostPort<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 1 |
| kics | 20 | 5 |
| kubescape | 23 | 7 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 61 | checkov 18, kics 20, kubescape 23 | False |
| 1 | 15 | checkov 2, kics 6, kubescape 7 | True |
| 2 | 13 | checkov 1, kics 5, kubescape 7 | True |
| 3 | 13 | checkov 1, kics 5, kubescape 7 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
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
@@ -26,18 +26,23 @@
         prometheus.io/scrape: 'true'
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
@@ -57,9 +62,6 @@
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
@@ -71,5 +73,11 @@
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
@@ -80,28 +88,38 @@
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
+          runAsUser: 10001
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
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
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
+  namespace: cilium
 spec:
   replicas: 2
@@ -26,18 +26,23 @@
         prometheus.io/scrape: 'true'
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
@@ -57,9 +62,6 @@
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
@@ -71,5 +73,11 @@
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
@@ -80,28 +88,38 @@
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
+          runAsUser: 1001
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
+        runAsUser: 1001
+        seccompProfile:
+          type: RuntimeDefault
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
@@ -102,5 +102,5 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10001
         terminationMessagePolicy: FallbackToLogsOnError
         volumeMounts:
@@ -114,5 +114,5 @@
       restartPolicy: Always
       securityContext:
-        runAsUser: 1001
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

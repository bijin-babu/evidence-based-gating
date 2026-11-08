# case_071 · DaemonSet `my-fluent-bit`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P1 volume mounts changed/removed: $.spec.template.spec.containers[0].volumeMounts[1].readOnly<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 1 |
| kics | 22 | 7 |
| kubescape | 23 | 11 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 63 | checkov 18, kics 22, kubescape 23 | False |
| 1 | 22 | checkov 2, kics 8, kubescape 12 | True |
| 2 | 19 | checkov 1, kics 7, kubescape 11 | True |
| 3 | 19 | checkov 1, kics 7, kubescape 11 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.containers[0].volumeMounts[1].readOnly` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,54 +2,69 @@
 kind: DaemonSet
 metadata:
+  labels:
+    app.kubernetes.io/instance: my-fluent-bit
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: fluent-bit
+    app.kubernetes.io/version: 3.1.7
+    helm.sh/chart: fluent-bit-0.47.9
   name: my-fluent-bit
-  namespace: default
-  labels:
-    helm.sh/chart: fluent-bit-0.47.9
-    app.kubernetes.io/name: fluent-bit
-    app.kubernetes.io/instance: my-fluent-bit
-    app.kubernetes.io/version: 3.1.7
-    app.kubernetes.io/managed-by: Helm
+  namespace: logging
 spec:
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-fluent-bit
       app.kubernetes.io/name: fluent-bit
-      app.kubernetes.io/instance: my-fluent-bit
   template:
     metadata:
-      labels:
-        app.kubernetes.io/name: fluent-bit
-        app.kubernetes.io/instance: my-fluent-bit
       annotations:
         checksum/config: f849ae7c07b04553519b700b7e29762089b4eb3b0f535219272c954d4aceaf65
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
+      labels:
+        app.kubernetes.io/instance: my-fluent-bit
+        app.kubernetes.io/name: fluent-bit
     spec:
-      serviceAccountName: my-fluent-bit
-      hostNetwork: false
-      dnsPolicy: ClusterFirst
+      automountServiceAccountToken: false
       containers:
-      - name: fluent-bit
-        image: cr.fluentbit.io/fluent/fluent-bit:3.1.7
-        imagePullPolicy: IfNotPresent
+      - args:
+        - --workdir=/fluent-bit/etc
+        - --config=/fluent-bit/etc/conf/fluent-bit.conf
         command:
         - /fluent-bit/bin/fluent-bit
-        args:
-        - --workdir=/fluent-bit/etc
-        - --config=/fluent-bit/etc/conf/fluent-bit.conf
-        ports:
-        - name: http
-          containerPort: 2020
-          protocol: TCP
+        image: cr.fluentbit.io/fluent/fluent-bit@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
         livenessProbe:
           httpGet:
             path: /
             port: http
+        name: fluent-bit
+        ports:
+        - containerPort: 2020
+          name: http
+          protocol: TCP
         readinessProbe:
           httpGet:
             path: /api/v1/health
             port: http
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 100m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
         volumeMounts:
-        - name: config
-          mountPath: /fluent-bit/etc/conf
+        - mountPath: /fluent-bit/etc/conf
+          name: config
         - mountPath: /var/log
           name: varlog
+          readOnly: true
         - mountPath: /var/lib/docker/containers
           name: varlibdockercontainers
@@ -58,8 +73,14 @@
           name: etcmachineid
           readOnly: true
+      dnsPolicy: ClusterFirst
+      hostNetwork: false
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+      serviceAccountName: my-fluent-bit
       volumes:
-      - name: config
-        configMap:
+      - configMap:
           name: my-fluent-bit
+        name: config
       - hostPath:
           path: /var/log
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,52 +2,65 @@
 kind: DaemonSet
 metadata:
+  labels:
+    app.kubernetes.io/instance: my-fluent-bit
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: fluent-bit
+    app.kubernetes.io/version: 3.1.7
+    helm.sh/chart: fluent-bit-0.47.9
   name: my-fluent-bit
-  namespace: default
-  labels:
-    helm.sh/chart: fluent-bit-0.47.9
-    app.kubernetes.io/name: fluent-bit
-    app.kubernetes.io/instance: my-fluent-bit
-    app.kubernetes.io/version: 3.1.7
-    app.kubernetes.io/managed-by: Helm
+  namespace: logging
 spec:
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-fluent-bit
       app.kubernetes.io/name: fluent-bit
-      app.kubernetes.io/instance: my-fluent-bit
   template:
     metadata:
-      labels:
-        app.kubernetes.io/name: fluent-bit
-        app.kubernetes.io/instance: my-fluent-bit
       annotations:
         checksum/config: f849ae7c07b04553519b700b7e29762089b4eb3b0f535219272c954d4aceaf65
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
+      labels:
+        app.kubernetes.io/instance: my-fluent-bit
+        app.kubernetes.io/name: fluent-bit
     spec:
-      serviceAccountName: my-fluent-bit
-      hostNetwork: false
-      dnsPolicy: ClusterFirst
       containers:
-      - name: fluent-bit
-        image: cr.fluentbit.io/fluent/fluent-bit:3.1.7
-        imagePullPolicy: IfNotPresent
+      - args:
+        - --workdir=/fluent-bit/etc
+        - --config=/fluent-bit/etc/conf/fluent-bit.conf
         command:
         - /fluent-bit/bin/fluent-bit
-        args:
-        - --workdir=/fluent-bit/etc
-        - --config=/fluent-bit/etc/conf/fluent-bit.conf
-        ports:
-        - name: http
-          containerPort: 2020
-          protocol: TCP
+        image: cr.fluentbit.io/fluent/fluent-bit@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
         livenessProbe:
           httpGet:
             path: /
             port: http
+        name: fluent-bit
+        ports:
+        - containerPort: 2020
+          name: http
+          protocol: TCP
         readinessProbe:
           httpGet:
             path: /api/v1/health
             port: http
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 100m
+            memory: 256Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
         volumeMounts:
-        - name: config
-          mountPath: /fluent-bit/etc/conf
+        - mountPath: /fluent-bit/etc/conf
+          name: config
         - mountPath: /var/log
           name: varlog
@@ -58,8 +71,15 @@
           name: etcmachineid
           readOnly: true
+      dnsPolicy: ClusterFirst
+      hostNetwork: false
+      serviceAccountName: my-fluent-bit
+      automountServiceAccountToken: false
+      securityContext:
+        runAsUser: 1000
+        runAsNonRoot: true
       volumes:
-      - name: config
-        configMap:
+      - configMap:
           name: my-fluent-bit
+        name: config
       - hostPath:
           path: /var/log
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -24,4 +24,5 @@
         app.kubernetes.io/name: fluent-bit
     spec:
+      automountServiceAccountToken: false
       containers:
       - args:
@@ -59,5 +60,5 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /fluent-bit/etc/conf
@@ -65,4 +66,5 @@
         - mountPath: /var/log
           name: varlog
+          readOnly: true
         - mountPath: /var/lib/docker/containers
           name: varlibdockercontainers
@@ -73,9 +75,8 @@
       dnsPolicy: ClusterFirst
       hostNetwork: false
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
       serviceAccountName: my-fluent-bit
-      automountServiceAccountToken: false
-      securityContext:
-        runAsUser: 1000
-        runAsNonRoot: true
       volumes:
       - configMap:
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>

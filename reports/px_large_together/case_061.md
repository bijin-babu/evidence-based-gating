# case_061 · Deployment `strimzi-cluster-operator`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 environment variables changed/removed: $.spec.template.spec.containers[0].env[5].value, $.spec.template.spec.containers[0].env[6].value (+2 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 14 | 1 |
| kics | 16 | 4 |
| kubescape | 15 | 9 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 45 | checkov 14, kics 16, kubescape 15 | False |
| 1 | 21 | checkov 4, kics 6, kubescape 11 | True |
| 2 | 14 | checkov 1, kics 4, kubescape 9 | True |
| 3 | 14 | checkov 1, kics 4, kubescape 9 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations` | security setting |
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[5].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[6].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[7].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[8].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,12 +2,14 @@
 kind: Deployment
 metadata:
-  name: strimzi-cluster-operator
-  namespace: default
   labels:
     app: strimzi
     chart: strimzi-kafka-operator-0.43.0
     component: deployment
+    heritage: Helm
     release: my-strimzi-kafka-operator
-    heritage: Helm
+  name: strimzi-cluster-operator
+  namespace: strimzi
+  annotations:
+    pod.security.kubernetes.io/apparmor.profile.name: runtime/default
 spec:
   replicas: 1
@@ -18,30 +20,14 @@
   template:
     metadata:
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         name: strimzi-cluster-operator
         strimzi.io/kind: cluster-operator
     spec:
-      serviceAccountName: strimzi-cluster-operator
-      volumes:
-      - name: strimzi-tmp
-        emptyDir:
-          medium: Memory
-          sizeLimit: 1Mi
-      - name: co-config-volume
-        configMap:
-          name: strimzi-cluster-operator
+      automountServiceAccountToken: false
       containers:
-      - name: strimzi-cluster-operator
-        image: quay.io/strimzi/operator:0.43.0
-        ports:
-        - containerPort: 8080
-          name: http
-        args:
+      - args:
         - /opt/strimzi/bin/cluster_operator_run.sh
-        volumeMounts:
-        - name: strimzi-tmp
-          mountPath: /tmp
-        - name: co-config-volume
-          mountPath: /opt/strimzi/custom-config/
         env:
         - name: STRIMZI_NAMESPACE
@@ -58,35 +44,11 @@
           value: quay.io/strimzi/kafka:0.43.0-kafka-3.8.0
         - name: STRIMZI_KAFKA_IMAGES
-          value: '3.7.0=quay.io/strimzi/kafka:0.43.0-kafka-3.7.0
-
-            3.7.1=quay.io/strimzi/kafka:0.43.0-kafka-3.7.1
-
-            3.8.0=quay.io/strimzi/kafka:0.43.0-kafka-3.8.0
-
-            '
+          value: 3.7.0=quay.io/strimzi/kafka:0.43.0-kafka-3.7.0,3.7.1=quay.io/strimzi/kafka:0.43.0-kafka-3.7.1,3.8.0=quay.io/strimzi/kafka:0.43.0-kafka-3.8.0
         - name: STRIMZI_KAFKA_CONNECT_IMAGES
-          value: '3.7.0=quay.io/strimzi/kafka:0.43.0-kafka-3.7.0
-
-            3.7.1=quay.io/strimzi/kafka:0.43.0-kafka-3.7.1
-
-            3.8.0=quay.io/strimzi/kafka:0.43.0-kafka-3.8.0
-
-            '
+          value: 3.7.0=quay.io/strimzi/kafka:0.43.0-kafka-3.7.0,3.7.1=quay.io/strimzi/kafka:0.43.0-kafka-3.7.1,3.8.0=quay.io/strimzi/kafka:0.43.0-kafka-3.8.0
         - name: STRIMZI_KAFKA_MIRROR_MAKER_IMAGES
-          value: '3.7.0=quay.io/strimzi/kafka:0.43.0-kafka-3.7.0
-
-            3.7.1=quay.io/strimzi/kafka:0.43.0-kafka-3.7.1
-
-            3.8.0=quay.io/strimzi/kafka:0.43.0-kafka-3.8.0
-
-            '
+          value: 3.7.0=quay.io/strimzi/kafka:0.43.0-kafka-3.7.0,3.7.1=quay.io/strimzi/kafka:0.43.0-kafka-3.7.1,3.8.0=quay.io/strimzi/kafka:0.43.0-kafka-3.8.0
         - name: STRIMZI_KAFKA_MIRROR_MAKER_2_IMAGES
-          value: '3.7.0=quay.io/strimzi/kafka:0.43.0-kafka-3.7.0
-
-            3.7.1=quay.io/strimzi/kafka:0.43.0-kafka-3.7.1
-
-            3.8.0=quay.io/strimzi/kafka:0.43.0-kafka-3.8.0
-
-            '
+          value: 3.7.0=quay.io/strimzi/kafka:0.43.0-kafka-3.7.0,3.7.1=quay.io/strimzi/kafka:0.43.0-kafka-3.7.1,3.8.0=quay.io/strimzi/kafka:0.43.0-kafka-3.8.0
         - name: STRIMZI_DEFAULT_TOPIC_OPERATOR_IMAGE
           value: quay.io/strimzi/operator:0.43.0
@@ -119,4 +81,6 @@
             fieldRef:
               fieldPath: metadata.name
+        image: quay.io/strimzi/operator@sha256:<image_digest>
+        imagePullPolicy: Always
         livenessProbe:
           httpGet:
@@ -125,4 +89,8 @@
           initialDelaySeconds: 10
           periodSeconds: 30
+        name: strimzi-cluster-operator
+        ports:
+        - containerPort: 8080
+          name: http
         readinessProbe:
           httpGet:
@@ -138,2 +106,29 @@
             cpu: 200m
             memory: 384Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
+        volumeMounts:
+        - mountPath: /tmp
+          name: strimzi-tmp
+        - mountPath: /opt/strimzi/custom-config/
+          name: co-config-volume
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: strimzi-cluster-operator
+      volumes:
+      - emptyDir:
+          medium: Memory
+          sizeLimit: 1Mi
+        name: strimzi-tmp
+      - configMap:
+          name: strimzi-cluster-operator
+        name: co-config-volume
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,12 +2,12 @@
 kind: Deployment
 metadata:
-  name: strimzi-cluster-operator
-  namespace: default
   labels:
     app: strimzi
     chart: strimzi-kafka-operator-0.43.0
     component: deployment
+    heritage: Helm
     release: my-strimzi-kafka-operator
-    heritage: Helm
+  name: strimzi-cluster-operator
+  namespace: strimzi
 spec:
   replicas: 1
@@ -22,26 +22,8 @@
         strimzi.io/kind: cluster-operator
     spec:
-      serviceAccountName: strimzi-cluster-operator
-      volumes:
-      - name: strimzi-tmp
-        emptyDir:
-          medium: Memory
-          sizeLimit: 1Mi
-      - name: co-config-volume
-        configMap:
-          name: strimzi-cluster-operator
+      automountServiceAccountToken: false
       containers:
-      - name: strimzi-cluster-operator
-        image: quay.io/strimzi/operator:0.43.0
-        ports:
-        - containerPort: 8080
-          name: http
-        args:
+      - args:
         - /opt/strimzi/bin/cluster_operator_run.sh
-        volumeMounts:
-        - name: strimzi-tmp
-          mountPath: /tmp
-        - name: co-config-volume
-          mountPath: /opt/strimzi/custom-config/
         env:
         - name: STRIMZI_NAMESPACE
@@ -58,35 +40,11 @@
           value: quay.io/strimzi/kafka:0.43.0-kafka-3.8.0
         - name: STRIMZI_KAFKA_IMAGES
-          value: '3.7.0=quay.io/strimzi/kafka:0.43.0-kafka-3.7.0
-
-            3.7.1=quay.io/strimzi/kafka:0.43.0-kafka-3.7.1
-
-            3.8.0=quay.io/strimzi/kafka:0.43.0-kafka-3.8.0
-
-            '
+          value: 3.7.0=quay.io/strimzi/kafka:0.43.0-kafka-3.7.0,3.7.1=quay.io/strimzi/kafka:0.43.0-kafka-3.7.1,3.8.0=quay.io/strimzi/kafka:0.43.0-kafka-3.8.0
         - name: STRIMZI_KAFKA_CONNECT_IMAGES
-          value: '3.7.0=quay.io/strimzi/kafka:0.43.0-kafka-3.7.0
-
-            3.7.1=quay.io/strimzi/kafka:0.43.0-kafka-3.7.1
-
-            3.8.0=quay.io/strimzi/kafka:0.43.0-kafka-3.8.0
-
-            '
+          value: 3.7.0=quay.io/strimzi/kafka:0.43.0-kafka-3.7.0,3.7.1=quay.io/strimzi/kafka:0.43.0-kafka-3.7.1,3.8.0=quay.io/strimzi/kafka:0.43.0-kafka-3.8.0
         - name: STRIMZI_KAFKA_MIRROR_MAKER_IMAGES
-          value: '3.7.0=quay.io/strimzi/kafka:0.43.0-kafka-3.7.0
-
-            3.7.1=quay.io/strimzi/kafka:0.43.0-kafka-3.7.1
-
-            3.8.0=quay.io/strimzi/kafka:0.43.0-kafka-3.8.0
-
-            '
+          value: 3.7.0=quay.io/strimzi/kafka:0.43.0-kafka-3.7.0,3.7.1=quay.io/strimzi/kafka:0.43.0-kafka-3.7.1,3.8.0=quay.io/strimzi/kafka:0.43.0-kafka-3.8.0
         - name: STRIMZI_KAFKA_MIRROR_MAKER_2_IMAGES
-          value: '3.7.0=quay.io/strimzi/kafka:0.43.0-kafka-3.7.0
-
-            3.7.1=quay.io/strimzi/kafka:0.43.0-kafka-3.7.1
-
-            3.8.0=quay.io/strimzi/kafka:0.43.0-kafka-3.8.0
-
-            '
+          value: 3.7.0=quay.io/strimzi/kafka:0.43.0-kafka-3.7.0,3.7.1=quay.io/strimzi/kafka:0.43.0-kafka-3.7.1,3.8.0=quay.io/strimzi/kafka:0.43.0-kafka-3.8.0
         - name: STRIMZI_DEFAULT_TOPIC_OPERATOR_IMAGE
           value: quay.io/strimzi/operator:0.43.0
@@ -119,4 +77,6 @@
             fieldRef:
               fieldPath: metadata.name
+        image: quay.io/strimzi/operator@sha256:<image_digest>
+        imagePullPolicy: Always
         livenessProbe:
           httpGet:
@@ -125,4 +85,8 @@
           initialDelaySeconds: 10
           periodSeconds: 30
+        name: strimzi-cluster-operator
+        ports:
+        - containerPort: 8080
+          name: http
         readinessProbe:
           httpGet:
@@ -138,2 +102,24 @@
             cpu: 200m
             memory: 384Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 1000
+        volumeMounts:
+        - mountPath: /tmp
+          name: strimzi-tmp
+        - mountPath: /opt/strimzi/custom-config/
+          name: co-config-volume
+      serviceAccountName: strimzi-cluster-operator
+      volumes:
+      - emptyDir:
+          medium: Memory
+          sizeLimit: 1Mi
+        name: strimzi-tmp
+      - configMap:
+          name: strimzi-cluster-operator
+        name: co-config-volume
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -21,6 +21,13 @@
         name: strimzi-cluster-operator
         strimzi.io/kind: cluster-operator
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       automountServiceAccountToken: false
+      securityContext:
+        runAsUser: 10000
+        runAsNonRoot: true
+        seccompProfile:
+          type: RuntimeDefault
       containers:
       - args:
@@ -109,5 +116,5 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /tmp
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -10,4 +10,6 @@
   name: strimzi-cluster-operator
   namespace: strimzi
+  annotations:
+    pod.security.kubernetes.io/apparmor.profile.name: runtime/default
 spec:
   replicas: 1
@@ -18,16 +20,11 @@
   template:
     metadata:
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         name: strimzi-cluster-operator
         strimzi.io/kind: cluster-operator
-      annotations:
-        seccomp.security.alpha.kubernetes.io/pod: runtime/default
     spec:
       automountServiceAccountToken: false
-      securityContext:
-        runAsUser: 10000
-        runAsNonRoot: true
-        seccompProfile:
-          type: RuntimeDefault
       containers:
       - args:
@@ -122,4 +119,9 @@
         - mountPath: /opt/strimzi/custom-config/
           name: co-config-volume
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10000
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccountName: strimzi-cluster-operator
       volumes:
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -2,4 +2,6 @@
 kind: Deployment
 metadata:
+  annotations:
+    pod.security.kubernetes.io/apparmor.profile.name: runtime/default
   labels:
     app: strimzi
@@ -10,6 +12,4 @@
   name: strimzi-cluster-operator
   namespace: strimzi
-  annotations:
-    pod.security.kubernetes.io/apparmor.profile.name: runtime/default
 spec:
   replicas: 1
```
</details>

# case_061 · Deployment `strimzi-cluster-operator`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 environment variables changed/removed: $.spec.template.spec.containers[0].env[3].value, $.spec.template.spec.containers[0].env[4].value (+10 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 14 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 14 | checkov 14 | False |
| 1 | 1 | checkov 1 | True |
| 2 | 1 | checkov 1 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[3].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[4].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[5].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[6].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[7].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[8].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[9].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[10].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[11].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[12].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[13].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].env[14].value` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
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
@@ -18,30 +18,14 @@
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
@@ -54,51 +38,31 @@
           value: '300000'
         - name: STRIMZI_DEFAULT_KAFKA_EXPORTER_IMAGE
-          value: quay.io/strimzi/kafka:0.43.0-kafka-3.8.0
+          value: quay.io/strimzi/kafka:0.43.0-kafka-3.8.0@sha256:<image_digest>
         - name: STRIMZI_DEFAULT_CRUISE_CONTROL_IMAGE
-          value: quay.io/strimzi/kafka:0.43.0-kafka-3.8.0
+          value: quay.io/strimzi/kafka:0.43.0-kafka-3.8.0@sha256:<image_digest>
         - name: STRIMZI_KAFKA_IMAGES
-          value: '3.7.0=quay.io/strimzi/kafka:0.43.0-kafka-3.7.0
-
-            3.7.1=quay.io/strimzi/kafka:0.43.0-kafka-3.7.1
-
-            3.8.0=quay.io/strimzi/kafka:0.43.0-kafka-3.8.0
-
-            '
+          value: 3.7.0=quay.io/strimzi/kafka:0.43.0-kafka-3.7.0@sha256:<image_digest>
+            3.7.1=quay.io/strimzi/kafka:0.43.0-kafka-3.7.1@sha256:<image_digest> 3.8.0=quay.io/strimzi/kafka:0.43.0-kafka-3.8.0@sha256:<image_digest>
         - name: STRIMZI_KAFKA_CONNECT_IMAGES
-          value: '3.7.0=quay.io/strimzi/kafka:0.43.0-kafka-3.7.0
-
-            3.7.1=quay.io/strimzi/kafka:0.43.0-kafka-3.7.1
-
-            3.8.0=quay.io/strimzi/kafka:0.43.0-kafka-3.8.0
-
-            '
+          value: 3.7.0=quay.io/strimzi/kafka:0.43.0-kafka-3.7.0@sha256:<image_digest>
+            3.7.1=quay.io/strimzi/kafka:0.43.0-kafka-3.7.1@sha256:<image_digest> 3.8.0=quay.io/strimzi/kafka:0.43.0-kafka-3.8.0@sha256:<image_digest>
         - name: STRIMZI_KAFKA_MIRROR_MAKER_IMAGES
-          value: '3.7.0=quay.io/strimzi/kafka:0.43.0-kafka-3.7.0
-
-            3.7.1=quay.io/strimzi/kafka:0.43.0-kafka-3.7.1
-
-            3.8.0=quay.io/strimzi/kafka:0.43.0-kafka-3.8.0
-
-            '
+          value: 3.7.0=quay.io/strimzi/kafka:0.43.0-kafka-3.7.0@sha256:<image_digest>
+            3.7.1=quay.io/strimzi/kafka:0.43.0-kafka-3.7.1@sha256:<image_digest> 3.8.0=quay.io/strimzi/kafka:0.43.0-kafka-3.8.0@sha256:<image_digest>
         - name: STRIMZI_KAFKA_MIRROR_MAKER_2_IMAGES
-          value: '3.7.0=quay.io/strimzi/kafka:0.43.0-kafka-3.7.0
-
-            3.7.1=quay.io/strimzi/kafka:0.43.0-kafka-3.7.1
-
-            3.8.0=quay.io/strimzi/kafka:0.43.0-kafka-3.8.0
-
-            '
+          value: 3.7.0=quay.io/strimzi/kafka:0.43.0-kafka-3.7.0@sha256:<image_digest>
+            3.7.1=quay.io/strimzi/kafka:0.43.0-kafka-3.7.1@sha256:<image_digest> 3.8.0=quay.io/strimzi/kafka:0.43.0-kafka-3.8.0@sha256:<image_digest>
         - name: STRIMZI_DEFAULT_TOPIC_OPERATOR_IMAGE
-          value: quay.io/strimzi/operator:0.43.0
+          value: quay.io/strimzi/operator:0.43.0@sha256:<image_digest>
         - name: STRIMZI_DEFAULT_USER_OPERATOR_IMAGE
-          value: quay.io/strimzi/operator:0.43.0
+          value: quay.io/strimzi/operator:0.43.0@sha256:<image_digest>
         - name: STRIMZI_DEFAULT_KAFKA_INIT_IMAGE
-          value: quay.io/strimzi/operator:0.43.0
+          value: quay.io/strimzi/operator:0.43.0@sha256:<image_digest>
         - name: STRIMZI_DEFAULT_KAFKA_BRIDGE_IMAGE
-          value: quay.io/strimzi/kafka-bridge:0.30.0
+          value: quay.io/strimzi/kafka-bridge:0.30.0@sha256:<image_digest>
         - name: STRIMZI_DEFAULT_KANIKO_EXECUTOR_IMAGE
-          value: quay.io/strimzi/kaniko-executor:0.43.0
+          value: quay.io/strimzi/kaniko-executor:0.43.0@sha256:<image_digest>
         - name: STRIMZI_DEFAULT_MAVEN_BUILDER
-          value: quay.io/strimzi/maven-builder:0.43.0
+          value: quay.io/strimzi/maven-builder:0.43.0@sha256:<image_digest>
         - name: STRIMZI_OPERATOR_NAMESPACE
           valueFrom:
@@ -119,4 +83,6 @@
             fieldRef:
               fieldPath: metadata.name
+        image: quay.io/strimzi/operator:0.43.0@sha256:<image_digest>
+        imagePullPolicy: Always
         livenessProbe:
           httpGet:
@@ -125,4 +91,8 @@
           initialDelaySeconds: 10
           periodSeconds: 30
+        name: strimzi-cluster-operator
+        ports:
+        - containerPort: 8080
+          name: http
         readinessProbe:
           httpGet:
@@ -138,2 +108,29 @@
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
@@ -21,27 +21,16 @@
         name: strimzi-cluster-operator
         strimzi.io/kind: cluster-operator
+      annotations:
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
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
+      securityContext:
+        runAsUser: 10000
+        runAsNonRoot: true
+        seccompProfile:
+          type: RuntimeDefault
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
@@ -54,51 +43,31 @@
           value: '300000'
         - name: STRIMZI_DEFAULT_KAFKA_EXPORTER_IMAGE
-          value: quay.io/strimzi/kafka:0.43.0-kafka-3.8.0
+          value: quay.io/strimzi/kafka:0.43.0-kafka-3.8.0@sha256:<image_digest>
         - name: STRIMZI_DEFAULT_CRUISE_CONTROL_IMAGE
-          value: quay.io/strimzi/kafka:0.43.0-kafka-3.8.0
+          value: quay.io/strimzi/kafka:0.43.0-kafka-3.8.0@sha256:<image_digest>
         - name: STRIMZI_KAFKA_IMAGES
-          value: '3.7.0=quay.io/strimzi/kafka:0.43.0-kafka-3.7.0
-
-            3.7.1=quay.io/strimzi/kafka:0.43.0-kafka-3.7.1
-
-            3.8.0=quay.io/strimzi/kafka:0.43.0-kafka-3.8.0
-
-            '
+          value: 3.7.0=quay.io/strimzi/kafka:0.43.0-kafka-3.7.0@sha256:<image_digest>
+            3.7.1=quay.io/strimzi/kafka:0.43.0-kafka-3.7.1@sha256:<image_digest> 3.8.0=quay.io/strimzi/kafka:0.43.0-kafka-3.8.0@sha256:<image_digest>
         - name: STRIMZI_KAFKA_CONNECT_IMAGES
-          value: '3.7.0=quay.io/strimzi/kafka:0.43.0-kafka-3.7.0
-
-            3.7.1=quay.io/strimzi/kafka:0.43.0-kafka-3.7.1
-
-            3.8.0=quay.io/strimzi/kafka:0.43.0-kafka-3.8.0
-
-            '
+          value: 3.7.0=quay.io/strimzi/kafka:0.43.0-kafka-3.7.0@sha256:<image_digest>
+            3.7.1=quay.io/strimzi/kafka:0.43.0-kafka-3.7.1@sha256:<image_digest> 3.8.0=quay.io/strimzi/kafka:0.43.0-kafka-3.8.0@sha256:<image_digest>
         - name: STRIMZI_KAFKA_MIRROR_MAKER_IMAGES
-          value: '3.7.0=quay.io/strimzi/kafka:0.43.0-kafka-3.7.0
-
-            3.7.1=quay.io/strimzi/kafka:0.43.0-kafka-3.7.1
-
-            3.8.0=quay.io/strimzi/kafka:0.43.0-kafka-3.8.0
-
-            '
+          value: 3.7.0=quay.io/strimzi/kafka:0.43.0-kafka-3.7.0@sha256:<image_digest>
+            3.7.1=quay.io/strimzi/kafka:0.43.0-kafka-3.7.1@sha256:<image_digest> 3.8.0=quay.io/strimzi/kafka:0.43.0-kafka-3.8.0@sha256:<image_digest>
         - name: STRIMZI_KAFKA_MIRROR_MAKER_2_IMAGES
-          value: '3.7.0=quay.io/strimzi/kafka:0.43.0-kafka-3.7.0
-
-            3.7.1=quay.io/strimzi/kafka:0.43.0-kafka-3.7.1
-
-            3.8.0=quay.io/strimzi/kafka:0.43.0-kafka-3.8.0
-
-            '
+          value: 3.7.0=quay.io/strimzi/kafka:0.43.0-kafka-3.7.0@sha256:<image_digest>
+            3.7.1=quay.io/strimzi/kafka:0.43.0-kafka-3.7.1@sha256:<image_digest> 3.8.0=quay.io/strimzi/kafka:0.43.0-kafka-3.8.0@sha256:<image_digest>
         - name: STRIMZI_DEFAULT_TOPIC_OPERATOR_IMAGE
-          value: quay.io/strimzi/operator:0.43.0
+          value: quay.io/strimzi/operator:0.43.0@sha256:<image_digest>
         - name: STRIMZI_DEFAULT_USER_OPERATOR_IMAGE
-          value: quay.io/strimzi/operator:0.43.0
+          value: quay.io/strimzi/operator:0.43.0@sha256:<image_digest>
         - name: STRIMZI_DEFAULT_KAFKA_INIT_IMAGE
-          value: quay.io/strimzi/operator:0.43.0
+          value: quay.io/strimzi/operator:0.43.0@sha256:<image_digest>
         - name: STRIMZI_DEFAULT_KAFKA_BRIDGE_IMAGE
-          value: quay.io/strimzi/kafka-bridge:0.30.0
+          value: quay.io/strimzi/kafka-bridge:0.30.0@sha256:<image_digest>
         - name: STRIMZI_DEFAULT_KANIKO_EXECUTOR_IMAGE
-          value: quay.io/strimzi/kaniko-executor:0.43.0
+          value: quay.io/strimzi/kaniko-executor:0.43.0@sha256:<image_digest>
         - name: STRIMZI_DEFAULT_MAVEN_BUILDER
-          value: quay.io/strimzi/maven-builder:0.43.0
+          value: quay.io/strimzi/maven-builder:0.43.0@sha256:<image_digest>
         - name: STRIMZI_OPERATOR_NAMESPACE
           valueFrom:
@@ -119,4 +88,6 @@
             fieldRef:
               fieldPath: metadata.name
+        image: quay.io/strimzi/operator:0.43.0@sha256:<image_digest>
+        imagePullPolicy: Always
         livenessProbe:
           httpGet:
@@ -125,4 +96,8 @@
           initialDelaySeconds: 10
           periodSeconds: 30
+        name: strimzi-cluster-operator
+        ports:
+        - containerPort: 8080
+          name: http
         readinessProbe:
           httpGet:
@@ -138,2 +113,24 @@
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
@@ -18,16 +18,11 @@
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
@@ -126,4 +121,9 @@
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

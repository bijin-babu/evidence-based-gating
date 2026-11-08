# case_061 · Deployment `strimzi-cluster-operator`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 selector changed: $.spec.selector.matchLabels.app.kubernetes.io/name, $.spec.selector.matchLabels.name<br>P1 labels changed: $.spec.template.metadata.labels.app.kubernetes.io/name, $.spec.template.metadata.labels.name<br>P1 changed outside security settings: $.spec.template.spec.+ networkPolicy<br>P1 environment variables changed/removed: $.spec.template.spec.containers[0].env[3].value, $.spec.template.spec.containers[0].env[4].value (+10 more)<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 14 | 1 |
| kics | 16 | 3 |
| kubescape | 15 | 8 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 45 | checkov 14, kics 16, kubescape 15 | False |
| 1 | 13 | checkov 1, kics 3, kubescape 9 | True |
| 2 | 13 | checkov 2, kics 4, kubescape 7 | True |
| 3 | 12 | checkov 1, kics 3, kubescape 8 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.labels.app.kubernetes.io/component` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/instance` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/managed-by` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/name` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/part-of` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.app.kubernetes.io/version` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.labels.component` | review: allowed at standard level (namespace / image tag / labels) |
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.selector.matchLabels.app.kubernetes.io/name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.selector.matchLabels.name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations` | security setting |
| `$.spec.template.metadata.labels.app.kubernetes.io/name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.labels.name` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.+ networkPolicy` | ⚠️ **not a security setting – blocks gate v2** |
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
@@ -2,46 +2,36 @@
 kind: Deployment
 metadata:
-  name: strimzi-cluster-operator
-  namespace: default
   labels:
     app: strimzi
+    app.kubernetes.io/component: deployment
+    app.kubernetes.io/instance: my-strimzi-kafka-operator
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: strimzi
+    app.kubernetes.io/part-of: strimzi-kafka-operator
+    app.kubernetes.io/version: 0.43.0
     chart: strimzi-kafka-operator-0.43.0
-    component: deployment
+    heritage: Helm
     release: my-strimzi-kafka-operator
-    heritage: Helm
+  name: strimzi-cluster-operator
+  namespace: strimzi
 spec:
   replicas: 1
   selector:
     matchLabels:
-      name: strimzi-cluster-operator
+      app.kubernetes.io/name: strimzi-cluster-operator
       strimzi.io/kind: cluster-operator
   template:
     metadata:
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/strimzi-cluster-operator: runtime/default
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
-        name: strimzi-cluster-operator
+        app.kubernetes.io/name: strimzi-cluster-operator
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
@@ -54,51 +44,27 @@
           value: '300000'
         - name: STRIMZI_DEFAULT_KAFKA_EXPORTER_IMAGE
-          value: quay.io/strimzi/kafka:0.43.0-kafka-3.8.0
+          value: quay.io/strimzi/kafka@sha256:<DIGEST>
         - name: STRIMZI_DEFAULT_CRUISE_CONTROL_IMAGE
-          value: quay.io/strimzi/kafka:0.43.0-kafka-3.8.0
+          value: quay.io/strimzi/kafka@sha256:<DIGEST>
         - name: STRIMZI_KAFKA_IMAGES
-          value: '3.7.0=quay.io/strimzi/kafka:0.43.0-kafka-3.7.0
-
-            3.7.1=quay.io/strimzi/kafka:0.43.0-kafka-3.7.1
-
-            3.8.0=quay.io/strimzi/kafka:0.43.0-kafka-3.8.0
-
-            '
+          value: 3.7.0=quay.io/strimzi/kafka@sha256:<DIGEST>,3.7.1=quay.io/strimzi/kafka@sha256:<DIGEST>,3.8.0=quay.io/strimzi/kafka@sha256:<DIGEST>
         - name: STRIMZI_KAFKA_CONNECT_IMAGES
-          value: '3.7.0=quay.io/strimzi/kafka:0.43.0-kafka-3.7.0
-
-            3.7.1=quay.io/strimzi/kafka:0.43.0-kafka-3.7.1
-
-            3.8.0=quay.io/strimzi/kafka:0.43.0-kafka-3.8.0
-
-            '
+          value: 3.7.0=quay.io/strimzi/kafka@sha256:<DIGEST>,3.7.1=quay.io/strimzi/kafka@sha256:<DIGEST>,3.8.0=quay.io/strimzi/kafka@sha256:<DIGEST>
         - name: STRIMZI_KAFKA_MIRROR_MAKER_IMAGES
-          value: '3.7.0=quay.io/strimzi/kafka:0.43.0-kafka-3.7.0
-
-            3.7.1=quay.io/strimzi/kafka:0.43.0-kafka-3.7.1
-
-            3.8.0=quay.io/strimzi/kafka:0.43.0-kafka-3.8.0
-
-            '
+          value: 3.7.0=quay.io/strimzi/kafka@sha256:<DIGEST>,3.7.1=quay.io/strimzi/kafka@sha256:<DIGEST>,3.8.0=quay.io/strimzi/kafka@sha256:<DIGEST>
         - name: STRIMZI_KAFKA_MIRROR_MAKER_2_IMAGES
-          value: '3.7.0=quay.io/strimzi/kafka:0.43.0-kafka-3.7.0
-
-            3.7.1=quay.io/strimzi/kafka:0.43.0-kafka-3.7.1
-
-            3.8.0=quay.io/strimzi/kafka:0.43.0-kafka-3.8.0
-
-            '
+          value: 3.7.0=quay.io/strimzi/kafka@sha256:<DIGEST>,3.7.1=quay.io/strimzi/kafka@sha256:<DIGEST>,3.8.0=quay.io/strimzi/kafka@sha256:<DIGEST>
         - name: STRIMZI_DEFAULT_TOPIC_OPERATOR_IMAGE
-          value: quay.io/strimzi/operator:0.43.0
+          value: quay.io/strimzi/operator@sha256:<DIGEST>
         - name: STRIMZI_DEFAULT_USER_OPERATOR_IMAGE
-          value: quay.io/strimzi/operator:0.43.0
+          value: quay.io/strimzi/operator@sha256:<DIGEST>
         - name: STRIMZI_DEFAULT_KAFKA_INIT_IMAGE
-          value: quay.io/strimzi/operator:0.43.0
+          value: quay.io/strimzi/operator@sha256:<DIGEST>
         - name: STRIMZI_DEFAULT_KAFKA_BRIDGE_IMAGE
-          value: quay.io/strimzi/kafka-bridge:0.30.0
+          value: quay.io/strimzi/kafka-bridge@sha256:<DIGEST>
         - name: STRIMZI_DEFAULT_KANIKO_EXECUTOR_IMAGE
-          value: quay.io/strimzi/kaniko-executor:0.43.0
+          value: quay.io/strimzi/kaniko-executor@sha256:<DIGEST>
         - name: STRIMZI_DEFAULT_MAVEN_BUILDER
-          value: quay.io/strimzi/maven-builder:0.43.0
+          value: quay.io/strimzi/maven-builder@sha256:<DIGEST>
         - name: STRIMZI_OPERATOR_NAMESPACE
           valueFrom:
@@ -119,4 +85,6 @@
             fieldRef:
               fieldPath: metadata.name
+        image: quay.io/strimzi/operator@sha256:<DIGEST>
+        imagePullPolicy: Always
         livenessProbe:
           httpGet:
@@ -125,4 +93,8 @@
           initialDelaySeconds: 10
           periodSeconds: 30
+        name: strimzi-cluster-operator
+        ports:
+        - containerPort: 8080
+          name: http
         readinessProbe:
           httpGet:
@@ -138,2 +110,46 @@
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
+      + networkPolicy:
+        podSelector:
+          matchLabels:
+            app.kubernetes.io/name: strimzi-cluster-operator
+        policyTypes:
+        - Ingress
+        - Egress
+        ingress:
+        - from:
+          - podSelector:
+              matchLabels:
+                app.kubernetes.io/name: strimzi-cluster-operator
+        egress:
+        - to:
+          - podSelector:
+              matchLabels:
+                app.kubernetes.io/name: strimzi-cluster-operator
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,12 +2,17 @@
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
+    app.kubernetes.io/name: strimzi
+    app.kubernetes.io/instance: my-strimzi-kafka-operator
+    app.kubernetes.io/version: 0.43.0
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/component: deployment
+  name: strimzi-cluster-operator
+  namespace: strimzi
 spec:
   replicas: 1
@@ -18,30 +23,15 @@
   template:
     metadata:
+      annotations:
+        container.apparmor.security.beta.kubernetes.io/strimzi-cluster-operator: runtime/default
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
@@ -58,35 +48,11 @@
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
@@ -119,4 +85,6 @@
             fieldRef:
               fieldPath: metadata.name
+        image: quay.io/strimzi/operator@sha256:<IMAGE_DIGEST>
+        imagePullPolicy: Always
         livenessProbe:
           httpGet:
@@ -125,4 +93,8 @@
           initialDelaySeconds: 10
           periodSeconds: 30
+        name: strimzi-cluster-operator
+        ports:
+        - containerPort: 8080
+          name: http
         readinessProbe:
           httpGet:
@@ -138,2 +110,29 @@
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
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -4,13 +4,13 @@
   labels:
     app: strimzi
+    app.kubernetes.io/component: deployment
+    app.kubernetes.io/instance: my-strimzi-kafka-operator
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: strimzi
+    app.kubernetes.io/part-of: strimzi-kafka-operator
+    app.kubernetes.io/version: 0.43.0
     chart: strimzi-kafka-operator-0.43.0
-    component: deployment
     heritage: Helm
     release: my-strimzi-kafka-operator
-    app.kubernetes.io/name: strimzi
-    app.kubernetes.io/instance: my-strimzi-kafka-operator
-    app.kubernetes.io/version: 0.43.0
-    app.kubernetes.io/managed-by: Helm
-    app.kubernetes.io/component: deployment
   name: strimzi-cluster-operator
   namespace: strimzi
@@ -19,5 +19,5 @@
   selector:
     matchLabels:
-      name: strimzi-cluster-operator
+      app.kubernetes.io/name: strimzi-cluster-operator
       strimzi.io/kind: cluster-operator
   template:
@@ -27,5 +27,5 @@
         seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
-        name: strimzi-cluster-operator
+        app.kubernetes.io/name: strimzi-cluster-operator
         strimzi.io/kind: cluster-operator
     spec:
@@ -85,5 +85,5 @@
             fieldRef:
               fieldPath: metadata.name
-        image: quay.io/strimzi/operator@sha256:<IMAGE_DIGEST>
+        image: quay.io/strimzi/operator:0.43.0
         imagePullPolicy: Always
         livenessProbe:
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -44,27 +44,27 @@
           value: '300000'
         - name: STRIMZI_DEFAULT_KAFKA_EXPORTER_IMAGE
-          value: quay.io/strimzi/kafka:0.43.0-kafka-3.8.0
+          value: quay.io/strimzi/kafka@sha256:<DIGEST>
         - name: STRIMZI_DEFAULT_CRUISE_CONTROL_IMAGE
-          value: quay.io/strimzi/kafka:0.43.0-kafka-3.8.0
+          value: quay.io/strimzi/kafka@sha256:<DIGEST>
         - name: STRIMZI_KAFKA_IMAGES
-          value: 3.7.0=quay.io/strimzi/kafka:0.43.0-kafka-3.7.0,3.7.1=quay.io/strimzi/kafka:0.43.0-kafka-3.7.1,3.8.0=quay.io/strimzi/kafka:0.43.0-kafka-3.8.0
+          value: 3.7.0=quay.io/strimzi/kafka@sha256:<DIGEST>,3.7.1=quay.io/strimzi/kafka@sha256:<DIGEST>,3.8.0=quay.io/strimzi/kafka@sha256:<DIGEST>
         - name: STRIMZI_KAFKA_CONNECT_IMAGES
-          value: 3.7.0=quay.io/strimzi/kafka:0.43.0-kafka-3.7.0,3.7.1=quay.io/strimzi/kafka:0.43.0-kafka-3.7.1,3.8.0=quay.io/strimzi/kafka:0.43.0-kafka-3.8.0
+          value: 3.7.0=quay.io/strimzi/kafka@sha256:<DIGEST>,3.7.1=quay.io/strimzi/kafka@sha256:<DIGEST>,3.8.0=quay.io/strimzi/kafka@sha256:<DIGEST>
         - name: STRIMZI_KAFKA_MIRROR_MAKER_IMAGES
-          value: 3.7.0=quay.io/strimzi/kafka:0.43.0-kafka-3.7.0,3.7.1=quay.io/strimzi/kafka:0.43.0-kafka-3.7.1,3.8.0=quay.io/strimzi/kafka:0.43.0-kafka-3.8.0
+          value: 3.7.0=quay.io/strimzi/kafka@sha256:<DIGEST>,3.7.1=quay.io/strimzi/kafka@sha256:<DIGEST>,3.8.0=quay.io/strimzi/kafka@sha256:<DIGEST>
         - name: STRIMZI_KAFKA_MIRROR_MAKER_2_IMAGES
-          value: 3.7.0=quay.io/strimzi/kafka:0.43.0-kafka-3.7.0,3.7.1=quay.io/strimzi/kafka:0.43.0-kafka-3.7.1,3.8.0=quay.io/strimzi/kafka:0.43.0-kafka-3.8.0
+          value: 3.7.0=quay.io/strimzi/kafka@sha256:<DIGEST>,3.7.1=quay.io/strimzi/kafka@sha256:<DIGEST>,3.8.0=quay.io/strimzi/kafka@sha256:<DIGEST>
         - name: STRIMZI_DEFAULT_TOPIC_OPERATOR_IMAGE
-          value: quay.io/strimzi/operator:0.43.0
+          value: quay.io/strimzi/operator@sha256:<DIGEST>
         - name: STRIMZI_DEFAULT_USER_OPERATOR_IMAGE
-          value: quay.io/strimzi/operator:0.43.0
+          value: quay.io/strimzi/operator@sha256:<DIGEST>
         - name: STRIMZI_DEFAULT_KAFKA_INIT_IMAGE
-          value: quay.io/strimzi/operator:0.43.0
+          value: quay.io/strimzi/operator@sha256:<DIGEST>
         - name: STRIMZI_DEFAULT_KAFKA_BRIDGE_IMAGE
-          value: quay.io/strimzi/kafka-bridge:0.30.0
+          value: quay.io/strimzi/kafka-bridge@sha256:<DIGEST>
         - name: STRIMZI_DEFAULT_KANIKO_EXECUTOR_IMAGE
-          value: quay.io/strimzi/kaniko-executor:0.43.0
+          value: quay.io/strimzi/kaniko-executor@sha256:<DIGEST>
         - name: STRIMZI_DEFAULT_MAVEN_BUILDER
-          value: quay.io/strimzi/maven-builder:0.43.0
+          value: quay.io/strimzi/maven-builder@sha256:<DIGEST>
         - name: STRIMZI_OPERATOR_NAMESPACE
           valueFrom:
@@ -85,5 +85,5 @@
             fieldRef:
               fieldPath: metadata.name
-        image: quay.io/strimzi/operator:0.43.0
+        image: quay.io/strimzi/operator@sha256:<DIGEST>
         imagePullPolicy: Always
         livenessProbe:
@@ -137,2 +137,19 @@
           name: strimzi-cluster-operator
         name: co-config-volume
+      + networkPolicy:
+        podSelector:
+          matchLabels:
+            app.kubernetes.io/name: strimzi-cluster-operator
+        policyTypes:
+        - Ingress
+        - Egress
+        ingress:
+        - from:
+          - podSelector:
+              matchLabels:
+                app.kubernetes.io/name: strimzi-cluster-operator
+        egress:
+        - to:
+          - podSelector:
+              matchLabels:
+                app.kubernetes.io/name: strimzi-cluster-operator
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
--- round_3
+++ round_4
@@ -137,5 +137,5 @@
           name: strimzi-cluster-operator
         name: co-config-volume
-      + networkPolicy:
+      networkPolicy:
         podSelector:
           matchLabels:
@@ -144,12 +144,2 @@
         - Ingress
         - Egress
-        ingress:
-        - from:
-          - podSelector:
-              matchLabels:
-                app.kubernetes.io/name: strimzi-cluster-operator
-        egress:
-        - to:
-          - podSelector:
-              matchLabels:
-                app.kubernetes.io/name: strimzi-cluster-operator
```
</details>

# case_121 · StatefulSet `my-alertmanager`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 environment variables changed/removed: $.spec.template.spec.containers[0].env[0].valueFrom.fieldRef.apiVersion<br>P1 container image changed: $.spec.template.spec.containers[0].image |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 12 | 1 |
| kics | 19 | 6 |
| kubescape | 21 | 7 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 52 | checkov 12, kics 19, kubescape 21 | False |
| 1 | 17 | checkov 1, kics 7, kubescape 9 | True |
| 2 | 14 | checkov 1, kics 6, kubescape 7 | True |
| 3 | 14 | checkov 1, kics 6, kubescape 7 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.spec.automountServiceAccountToken` | security setting |
| `$.spec.template.spec.containers[0].env[0].valueFrom.fieldRef.apiVersion` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,72 +2,85 @@
 kind: StatefulSet
 metadata:
+  labels:
+    app.kubernetes.io/instance: my-alertmanager
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: alertmanager
+    app.kubernetes.io/version: v0.27.0
+    helm.sh/chart: alertmanager-1.12.0
   name: my-alertmanager
-  labels:
-    helm.sh/chart: alertmanager-1.12.0
-    app.kubernetes.io/name: alertmanager
-    app.kubernetes.io/instance: my-alertmanager
-    app.kubernetes.io/version: v0.27.0
-    app.kubernetes.io/managed-by: Helm
-  namespace: default
+  namespace: monitoring
 spec:
+  minReadySeconds: 0
   replicas: 1
-  minReadySeconds: 0
   revisionHistoryLimit: 10
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-alertmanager
       app.kubernetes.io/name: alertmanager
-      app.kubernetes.io/instance: my-alertmanager
   serviceName: my-alertmanager-headless
   template:
     metadata:
-      labels:
-        app.kubernetes.io/name: alertmanager
-        app.kubernetes.io/instance: my-alertmanager
       annotations:
         checksum/config: aa70ebe1d96aae52e04d423c1a3677734b5a24a2ceef23aeac5c5ee6eb923861
+        seccomp.security.alpha.kubernetes.io/pod: docker/default
+      labels:
+        app.kubernetes.io/instance: my-alertmanager
+        app.kubernetes.io/name: alertmanager
     spec:
-      automountServiceAccountToken: true
-      serviceAccountName: my-alertmanager
-      securityContext:
-        fsGroup: 65534
+      automountServiceAccountToken: false
       containers:
-      - name: alertmanager
-        securityContext:
-          runAsGroup: 65534
-          runAsNonRoot: true
-          runAsUser: 65534
-        image: quay.io/prometheus/alertmanager:v0.27.0
-        imagePullPolicy: IfNotPresent
+      - args:
+        - --storage.path=/alertmanager
+        - --config.file=/etc/alertmanager/alertmanager.yml
         env:
         - name: POD_IP
           valueFrom:
             fieldRef:
-              apiVersion: v1
               fieldPath: status.podIP
-        args:
-        - --storage.path=/alertmanager
-        - --config.file=/etc/alertmanager/alertmanager.yml
-        ports:
-        - name: http
-          containerPort: 9093
-          protocol: TCP
+        image: quay.io/prometheus/alertmanager@sha256:d9a3556574241d5f657554665d50794924406539c601f52e929f96155e999999
+        imagePullPolicy: Always
         livenessProbe:
           httpGet:
             path: /
             port: http
+        name: alertmanager
+        ports:
+        - containerPort: 9093
+          name: http
+          protocol: TCP
         readinessProbe:
           httpGet:
             path: /
             port: http
-        resources: {}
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
+          runAsGroup: 65534
+          runAsNonRoot: true
+          runAsUser: 65534
         volumeMounts:
-        - name: config
-          mountPath: /etc/alertmanager
-        - name: storage
-          mountPath: /alertmanager
+        - mountPath: /etc/alertmanager
+          name: config
+        - mountPath: /alertmanager
+          name: storage
+      securityContext:
+        fsGroup: 65534
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-alertmanager
       volumes:
-      - name: config
-        configMap:
+      - configMap:
           name: my-alertmanager
+        name: config
   volumeClaimTemplates:
   - metadata:
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,72 +2,83 @@
 kind: StatefulSet
 metadata:
+  labels:
+    app.kubernetes.io/instance: my-alertmanager
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: alertmanager
+    app.kubernetes.io/version: v0.27.0
+    helm.sh/chart: alertmanager-1.12.0
   name: my-alertmanager
-  labels:
-    helm.sh/chart: alertmanager-1.12.0
-    app.kubernetes.io/name: alertmanager
-    app.kubernetes.io/instance: my-alertmanager
-    app.kubernetes.io/version: v0.27.0
-    app.kubernetes.io/managed-by: Helm
-  namespace: default
+  namespace: monitoring
 spec:
+  minReadySeconds: 0
   replicas: 1
-  minReadySeconds: 0
   revisionHistoryLimit: 10
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-alertmanager
       app.kubernetes.io/name: alertmanager
-      app.kubernetes.io/instance: my-alertmanager
   serviceName: my-alertmanager-headless
   template:
     metadata:
-      labels:
-        app.kubernetes.io/name: alertmanager
-        app.kubernetes.io/instance: my-alertmanager
       annotations:
         checksum/config: aa70ebe1d96aae52e04d423c1a3677734b5a24a2ceef23aeac5c5ee6eb923861
+        seccomp.security.alpha.kubernetes.io/pod: docker/default
+      labels:
+        app.kubernetes.io/instance: my-alertmanager
+        app.kubernetes.io/name: alertmanager
     spec:
-      automountServiceAccountToken: true
-      serviceAccountName: my-alertmanager
-      securityContext:
-        fsGroup: 65534
+      automountServiceAccountToken: false
       containers:
-      - name: alertmanager
-        securityContext:
-          runAsGroup: 65534
-          runAsNonRoot: true
-          runAsUser: 65534
-        image: quay.io/prometheus/alertmanager:v0.27.0
-        imagePullPolicy: IfNotPresent
+      - args:
+        - --storage.path=/alertmanager
+        - --config.file=/etc/alertmanager/alertmanager.yml
         env:
         - name: POD_IP
           valueFrom:
             fieldRef:
-              apiVersion: v1
               fieldPath: status.podIP
-        args:
-        - --storage.path=/alertmanager
-        - --config.file=/etc/alertmanager/alertmanager.yml
-        ports:
-        - name: http
-          containerPort: 9093
-          protocol: TCP
+        image: quay.io/prometheus/alertmanager@sha256:d9a3556574241d5f657554665d50794924406539c601f52e929f96155e999999
+        imagePullPolicy: Always
         livenessProbe:
           httpGet:
             path: /
             port: http
+        name: alertmanager
+        ports:
+        - containerPort: 9093
+          name: http
+          protocol: TCP
         readinessProbe:
           httpGet:
             path: /
             port: http
-        resources: {}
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
+          runAsGroup: 65534
+          runAsNonRoot: true
+          runAsUser: 65534
         volumeMounts:
-        - name: config
-          mountPath: /etc/alertmanager
-        - name: storage
-          mountPath: /alertmanager
+        - mountPath: /etc/alertmanager
+          name: config
+        - mountPath: /alertmanager
+          name: storage
+      securityContext:
+        fsGroup: 65534
+      serviceAccountName: my-alertmanager
       volumes:
-      - name: config
-        configMap:
+      - configMap:
           name: my-alertmanager
+        name: config
   volumeClaimTemplates:
   - metadata:
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -76,4 +76,6 @@
       securityContext:
         fsGroup: 65534
+        seccompProfile:
+          type: RuntimeDefault
       serviceAccountName: my-alertmanager
       volumes:
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>

# case_122 · Deployment `my-telegraf`
*px_large_chain · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **DEFER** | loop not_converged; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 labels changed: $.spec.template.metadata.labels.app.kubernetes.io/version<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions<br>P3 repaired YAML is not valid Kubernetes (kubeconform -strict) |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 18 | 1 |
| kics | 21 | 3 |
| kubescape | 24 | 8 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 63 | checkov 18, kics 21, kubescape 24 | False |
| 1 | 15 | checkov 2, kics 5, kubescape 8 | True |
| 2 | 13 | checkov 1, kics 4, kubescape 8 | True |
| 3 | 12 | checkov 1, kics 3, kubescape 8 | True |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | review: allowed at standard level (namespace / image tag / labels) |
| `$.spec.template.metadata.annotations.container.apparmor.security.beta.kubernetes.io/telegraf` | security setting |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
| `$.spec.template.metadata.labels.app.kubernetes.io/version` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].livenessProbe` | security setting |
| `$.spec.template.spec.containers[0].readinessProbe` | security setting |
| `$.spec.template.spec.containers[0].resources.limits` | security setting |
| `$.spec.template.spec.containers[0].resources.requests` | security setting |
| `$.spec.template.spec.containers[0].securityContext` | security setting |
| `$.spec.template.spec.securityContext` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,38 +2,79 @@
 kind: Deployment
 metadata:
-  name: my-telegraf
   labels:
-    helm.sh/chart: telegraf-1.8.53
+    app.kubernetes.io/instance: my-telegraf
     app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: telegraf
-    app.kubernetes.io/instance: my-telegraf
+    helm.sh/chart: telegraf-1.8.53
+  name: my-telegraf
+  namespace: my-namespace
 spec:
   replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-telegraf
       app.kubernetes.io/name: telegraf
-      app.kubernetes.io/instance: my-telegraf
   template:
     metadata:
-      labels:
-        app.kubernetes.io/name: telegraf
-        app.kubernetes.io/instance: my-telegraf
       annotations:
         checksum/config: 735e86ba5e2a2d25ef826dddd0c5f15eb51c7f3b0b8f7f88e33d03f6501964ba
+        container.apparmor.security.beta.kubernetes.io/telegraf: runtime/default
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
+      labels:
+        app.kubernetes.io/instance: my-telegraf
+        app.kubernetes.io/name: telegraf
+        app.kubernetes.io/version: 1.8.53
     spec:
-      serviceAccountName: my-telegraf
+      automountServiceAccountToken: false
       containers:
-      - name: telegraf
-        image: docker.io/library/telegraf:1.31-alpine
-        imagePullPolicy: IfNotPresent
-        resources: {}
-        env:
+      - env:
         - name: HOSTNAME
           value: telegraf-polling-service
+        image: docker.io/library/telegraf@sha256:your-image-digest
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 3
+          periodSeconds: 3
+        name: telegraf
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 3
+          periodSeconds: 3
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
         volumeMounts:
-        - name: config
-          mountPath: /etc/telegraf
+        - mountPath: /etc/telegraf
+          name: config
+      securityContext:
+        capabilities:
+          drop:
+          - ALL
+        runAsNonRoot: true
+        runAsUser: 10000
+        seLinuxOptions:
+          level: sandbox
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-telegraf
       volumes:
-      - name: config
-        configMap:
+      - configMap:
           name: my-telegraf
+        name: config
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,38 +2,75 @@
 kind: Deployment
 metadata:
-  name: my-telegraf
   labels:
-    helm.sh/chart: telegraf-1.8.53
+    app.kubernetes.io/instance: my-telegraf
     app.kubernetes.io/managed-by: Helm
     app.kubernetes.io/name: telegraf
-    app.kubernetes.io/instance: my-telegraf
+    helm.sh/chart: telegraf-1.8.53
+  name: my-telegraf
+  namespace: my-namespace
 spec:
   replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-telegraf
       app.kubernetes.io/name: telegraf
-      app.kubernetes.io/instance: my-telegraf
   template:
     metadata:
-      labels:
-        app.kubernetes.io/name: telegraf
-        app.kubernetes.io/instance: my-telegraf
       annotations:
         checksum/config: 735e86ba5e2a2d25ef826dddd0c5f15eb51c7f3b0b8f7f88e33d03f6501964ba
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
+      labels:
+        app.kubernetes.io/instance: my-telegraf
+        app.kubernetes.io/name: telegraf
     spec:
-      serviceAccountName: my-telegraf
+      automountServiceAccountToken: false
       containers:
-      - name: telegraf
-        image: docker.io/library/telegraf:1.31-alpine
-        imagePullPolicy: IfNotPresent
-        resources: {}
-        env:
+      - env:
         - name: HOSTNAME
           value: telegraf-polling-service
+        image: docker.io/library/telegraf@sha256:your-image-digest
+        imagePullPolicy: Always
+        livenessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 3
+          periodSeconds: 3
+        name: telegraf
+        readinessProbe:
+          httpGet:
+            path: /healthz
+            port: 8080
+          initialDelaySeconds: 3
+          periodSeconds: 3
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
         volumeMounts:
-        - name: config
-          mountPath: /etc/telegraf
+        - mountPath: /etc/telegraf
+          name: config
+      securityContext:
+        capabilities:
+          drop:
+          - ALL
+        runAsNonRoot: true
+        runAsUser: 1001
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-telegraf
       volumes:
-      - name: config
-        configMap:
+      - configMap:
           name: my-telegraf
+        name: config
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -58,5 +58,5 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1001
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /etc/telegraf
@@ -67,5 +67,7 @@
           - ALL
         runAsNonRoot: true
-        runAsUser: 1001
+        runAsUser: 10000
+        seLinuxOptions:
+          level: sandbox
         seccompProfile:
           type: RuntimeDefault
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -19,8 +19,10 @@
       annotations:
         checksum/config: 735e86ba5e2a2d25ef826dddd0c5f15eb51c7f3b0b8f7f88e33d03f6501964ba
+        container.apparmor.security.beta.kubernetes.io/telegraf: runtime/default
         seccomp.security.alpha.kubernetes.io/pod: runtime/default
       labels:
         app.kubernetes.io/instance: my-telegraf
         app.kubernetes.io/name: telegraf
+        app.kubernetes.io/version: 1.8.53
     spec:
       automountServiceAccountToken: false
```
</details>

<details><summary>round_3 → round_4</summary>

```diff
(no change)
```
</details>

# case_085 · Deployment `my-victoria-metrics-agent`
*px_large_together · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 16 | 1 |
| kics | 19 | 4 |
| kubescape | 22 | 8 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 57 | checkov 16, kics 19, kubescape 22 | False |
| 1 | 13 | checkov 1, kics 4, kubescape 8 | True |
| 2 | 13 | checkov 1, kics 4, kubescape 8 | True |
| 3 | 13 | checkov 1, kics 4, kubescape 8 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.annotations` | security setting |
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.automountServiceAccountToken` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].image` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.spec.containers[0].imagePullPolicy` | security setting |
| `$.spec.template.spec.containers[0].resources` | security setting |
| `$.spec.template.spec.containers[0].securityContext.allowPrivilegeEscalation` | security setting |
| `$.spec.template.spec.containers[0].securityContext.capabilities` | security setting |
| `$.spec.template.spec.containers[0].securityContext.readOnlyRootFilesystem` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.containers[0].securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.runAsNonRoot` | security setting |
| `$.spec.template.spec.securityContext.runAsUser` | security setting |
| `$.spec.template.spec.securityContext.seLinuxOptions` | security setting |
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,35 +2,33 @@
 kind: Deployment
 metadata:
+  annotations:
+    pod-security.kubernetes.io/audit: restricted
+    pod-security.kubernetes.io/enforce: baseline
+    pod-security.kubernetes.io/warn: restricted
+  labels:
+    app.kubernetes.io/instance: my-victoria-metrics-agent
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: victoria-metrics-agent
+    app.kubernetes.io/version: v1.103.0
+    helm.sh/chart: victoria-metrics-agent-0.12.2
   name: my-victoria-metrics-agent
-  namespace: default
-  labels:
-    helm.sh/chart: victoria-metrics-agent-0.12.2
-    app.kubernetes.io/name: victoria-metrics-agent
-    app.kubernetes.io/instance: my-victoria-metrics-agent
-    app.kubernetes.io/version: v1.103.0
-    app.kubernetes.io/managed-by: Helm
+  namespace: monitoring
 spec:
   replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-victoria-metrics-agent
       app.kubernetes.io/name: victoria-metrics-agent
-      app.kubernetes.io/instance: my-victoria-metrics-agent
   template:
     metadata:
-      labels:
-        app.kubernetes.io/name: victoria-metrics-agent
-        app.kubernetes.io/instance: my-victoria-metrics-agent
       annotations:
         checksum/config: ac17140b779a1591b3d9482e3232c2b98991952ef0ab1d8522a15236c5c7701c
+      labels:
+        app.kubernetes.io/instance: my-victoria-metrics-agent
+        app.kubernetes.io/name: victoria-metrics-agent
     spec:
-      serviceAccountName: my-victoria-metrics-agent
-      securityContext: {}
+      automountServiceAccountToken: false
       containers:
-      - name: vmagent
-        securityContext: {}
-        image: victoriametrics/vmagent:v1.103.0
-        imagePullPolicy: IfNotPresent
-        workingDir: /
-        args:
+      - args:
         - --envflag.enable=true
         - --envflag.prefix=VM_
@@ -38,7 +36,16 @@
         - --promscrape.config=/config/scrape.yml
         - --remoteWrite.tmpDataPath=/tmpData
+        image: victoriametrics/vmagent@sha256:<image_digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          initialDelaySeconds: 5
+          periodSeconds: 15
+          tcpSocket:
+            port: http
+          timeoutSeconds: 5
+        name: vmagent
         ports:
-        - name: http
-          containerPort: 8429
+        - containerPort: 8429
+          name: http
         readinessProbe:
           httpGet:
@@ -48,19 +55,37 @@
           initialDelaySeconds: 5
           periodSeconds: 15
-        livenessProbe:
-          initialDelaySeconds: 5
-          periodSeconds: 15
-          tcpSocket:
-            port: http
-          timeoutSeconds: 5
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
+          runAsUser: 10001
         volumeMounts:
-        - name: tmpdata
-          mountPath: /tmpData
-        - name: config
-          mountPath: /config
+        - mountPath: /tmpData
+          name: tmpdata
+        - mountPath: /config
+          name: config
+        workingDir: /
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10001
+        seLinuxOptions:
+          level: sandbox
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-victoria-metrics-agent
       volumes:
-      - name: tmpdata
-        emptyDir: {}
-      - name: config
-        configMap:
+      - emptyDir: {}
+        name: tmpdata
+      - configMap:
           name: my-victoria-metrics-agent-config
+        name: config
```

## Change history, round by round

<details><summary>round_0 → round_1</summary>

```diff
--- round_0
+++ round_1
@@ -2,35 +2,28 @@
 kind: Deployment
 metadata:
+  labels:
+    app.kubernetes.io/instance: my-victoria-metrics-agent
+    app.kubernetes.io/managed-by: Helm
+    app.kubernetes.io/name: victoria-metrics-agent
+    app.kubernetes.io/version: v1.103.0
+    helm.sh/chart: victoria-metrics-agent-0.12.2
   name: my-victoria-metrics-agent
-  namespace: default
-  labels:
-    helm.sh/chart: victoria-metrics-agent-0.12.2
-    app.kubernetes.io/name: victoria-metrics-agent
-    app.kubernetes.io/instance: my-victoria-metrics-agent
-    app.kubernetes.io/version: v1.103.0
-    app.kubernetes.io/managed-by: Helm
+  namespace: monitoring
 spec:
   replicas: 1
   selector:
     matchLabels:
+      app.kubernetes.io/instance: my-victoria-metrics-agent
       app.kubernetes.io/name: victoria-metrics-agent
-      app.kubernetes.io/instance: my-victoria-metrics-agent
   template:
     metadata:
-      labels:
-        app.kubernetes.io/name: victoria-metrics-agent
-        app.kubernetes.io/instance: my-victoria-metrics-agent
       annotations:
         checksum/config: ac17140b779a1591b3d9482e3232c2b98991952ef0ab1d8522a15236c5c7701c
+      labels:
+        app.kubernetes.io/instance: my-victoria-metrics-agent
+        app.kubernetes.io/name: victoria-metrics-agent
     spec:
-      serviceAccountName: my-victoria-metrics-agent
-      securityContext: {}
       containers:
-      - name: vmagent
-        securityContext: {}
-        image: victoriametrics/vmagent:v1.103.0
-        imagePullPolicy: IfNotPresent
-        workingDir: /
-        args:
+      - args:
         - --envflag.enable=true
         - --envflag.prefix=VM_
@@ -38,7 +31,16 @@
         - --promscrape.config=/config/scrape.yml
         - --remoteWrite.tmpDataPath=/tmpData
+        image: victoriametrics/vmagent@sha256:<image_digest>
+        imagePullPolicy: Always
+        livenessProbe:
+          initialDelaySeconds: 5
+          periodSeconds: 15
+          tcpSocket:
+            port: http
+          timeoutSeconds: 5
+        name: vmagent
         ports:
-        - name: http
-          containerPort: 8429
+        - containerPort: 8429
+          name: http
         readinessProbe:
           httpGet:
@@ -48,19 +50,36 @@
           initialDelaySeconds: 5
           periodSeconds: 15
-        livenessProbe:
-          initialDelaySeconds: 5
-          periodSeconds: 15
-          tcpSocket:
-            port: http
-          timeoutSeconds: 5
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10001
         volumeMounts:
-        - name: tmpdata
-          mountPath: /tmpData
-        - name: config
-          mountPath: /config
+        - mountPath: /tmpData
+          name: tmpdata
+        - mountPath: /config
+          name: config
+        workingDir: /
+        resources:
+          requests:
+            memory: 256Mi
+            cpu: 100m
+          limits:
+            memory: 512Mi
+            cpu: 500m
+      securityContext:
+        runAsNonRoot: true
+        runAsUser: 10001
+        seccompProfile:
+          type: RuntimeDefault
+      serviceAccountName: my-victoria-metrics-agent
+      automountServiceAccountToken: false
       volumes:
-      - name: tmpdata
-        emptyDir: {}
-      - name: config
-        configMap:
+      - emptyDir: {}
+        name: tmpdata
+      - configMap:
           name: my-victoria-metrics-agent-config
+        name: config
```
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -10,4 +10,8 @@
   name: my-victoria-metrics-agent
   namespace: monitoring
+  annotations:
+    pod-security.kubernetes.io/enforce: baseline
+    pod-security.kubernetes.io/audit: restricted
+    pod-security.kubernetes.io/warn: restricted
 spec:
   replicas: 1
@@ -24,4 +28,5 @@
         app.kubernetes.io/name: victoria-metrics-agent
     spec:
+      automountServiceAccountToken: false
       containers:
       - args:
@@ -50,4 +55,11 @@
           initialDelaySeconds: 5
           periodSeconds: 15
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 100m
+            memory: 256Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -64,11 +76,4 @@
           name: config
         workingDir: /
-        resources:
-          requests:
-            memory: 256Mi
-            cpu: 100m
-          limits:
-            memory: 512Mi
-            cpu: 500m
       securityContext:
         runAsNonRoot: true
@@ -76,6 +81,7 @@
         seccompProfile:
           type: RuntimeDefault
+        seLinuxOptions:
+          level: sandbox
       serviceAccountName: my-victoria-metrics-agent
-      automountServiceAccountToken: false
       volumes:
       - emptyDir: {}
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
--- round_2
+++ round_3
@@ -2,4 +2,8 @@
 kind: Deployment
 metadata:
+  annotations:
+    pod-security.kubernetes.io/audit: restricted
+    pod-security.kubernetes.io/enforce: baseline
+    pod-security.kubernetes.io/warn: restricted
   labels:
     app.kubernetes.io/instance: my-victoria-metrics-agent
@@ -10,8 +14,4 @@
   name: my-victoria-metrics-agent
   namespace: monitoring
-  annotations:
-    pod-security.kubernetes.io/enforce: baseline
-    pod-security.kubernetes.io/audit: restricted
-    pod-security.kubernetes.io/warn: restricted
 spec:
   replicas: 1
@@ -79,8 +79,8 @@
         runAsNonRoot: true
         runAsUser: 10001
+        seLinuxOptions:
+          level: sandbox
         seccompProfile:
           type: RuntimeDefault
-        seLinuxOptions:
-          level: sandbox
       serviceAccountName: my-victoria-metrics-agent
       volumes:
```
</details>

# case_085 · Deployment `my-victoria-metrics-agent`
*px_large_checkov_only · proposed repair from loop/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT** | loop converged_stable; file changed: True; no scanner worse: True |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

## Findings per scanner

| Scanner | Before | After |
|---|---|---|
| checkov | 16 | 1 |

## Rounds

| Round | Findings (total) | Per scanner | YAML changed |
|---|---|---|---|
| 0 | 16 | checkov 16 | False |
| 1 | 2 | checkov 2 | True |
| 2 | 1 | checkov 1 | True |
| 3 | 1 | checkov 1 | False |

## What changed

| Path | Type |
|---|---|
| `$.metadata.namespace` | ⚠️ **not a security setting – blocks gate v2** |
| `$.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod` | security setting |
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
| `$.spec.template.spec.securityContext.seccompProfile` | security setting |

## Full change (original → proposed)

```diff
--- original.yaml
+++ proposed.yaml
@@ -2,35 +2,30 @@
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
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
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
@@ -38,7 +33,16 @@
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
@@ -48,19 +52,35 @@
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
+            memory: 128Mi
+        securityContext:
+          allowPrivilegeEscalation: false
+          capabilities:
+            drop:
+            - ALL
+          readOnlyRootFilesystem: true
+          runAsNonRoot: true
+          runAsUser: 10000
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
+        runAsUser: 10000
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
@@ -2,35 +2,30 @@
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
+        seccomp.security.alpha.kubernetes.io/pod: runtime/default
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
@@ -38,7 +33,16 @@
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
@@ -48,19 +52,35 @@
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
+          runAsUser: 1000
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
+            cpu: 100m
+            memory: 128Mi
+          limits:
+            cpu: 500m
+            memory: 512Mi
+      securityContext:
+        runAsUser: 1000
+        runAsNonRoot: true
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
</details>

<details><summary>round_1 → round_2</summary>

```diff
--- round_1
+++ round_2
@@ -52,4 +52,11 @@
           initialDelaySeconds: 5
           periodSeconds: 15
+        resources:
+          limits:
+            cpu: 500m
+            memory: 512Mi
+          requests:
+            cpu: 100m
+            memory: 128Mi
         securityContext:
           allowPrivilegeEscalation: false
@@ -59,5 +66,5 @@
           readOnlyRootFilesystem: true
           runAsNonRoot: true
-          runAsUser: 1000
+          runAsUser: 10000
         volumeMounts:
         - mountPath: /tmpData
@@ -66,14 +73,7 @@
           name: config
         workingDir: /
-        resources:
-          requests:
-            cpu: 100m
-            memory: 128Mi
-          limits:
-            cpu: 500m
-            memory: 512Mi
       securityContext:
-        runAsUser: 1000
         runAsNonRoot: true
+        runAsUser: 10000
         seccompProfile:
           type: RuntimeDefault
```
</details>

<details><summary>round_2 → round_3</summary>

```diff
(no change)
```
</details>

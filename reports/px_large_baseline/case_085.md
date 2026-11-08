# case_085 · Deployment `my-victoria-metrics-agent`
*px_large_baseline · proposed repair from px_large_baseline/*

## Decision

| Gate | Decision | Why |
|---|---|---|
| v1 (scanner evidence) | **ACCEPT (baseline has no gate)** | loop completed; file changed: True; no scanner worse: None |
| v2 (+ preservation, standard level) | **DEFER** | P1 namespace changed: $.metadata.namespace<br>P1 container image changed: $.spec.template.spec.containers[0].image<br>P2 service-account token disabled, but the chart gives this ServiceAccount RBAC permissions |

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
@@ -2,35 +2,35 @@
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
+      securityContext:
+        runAsUser: 10001
+        runAsNonRoot: true
+        seccompProfile:
+          type: RuntimeDefault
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
@@ -38,7 +38,16 @@
         - --promscrape.config=/config/scrape.yml
         - --remoteWrite.tmpDataPath=/tmpData
+        image: victoriametrics/vmagent@sha256:<digest>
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
@@ -48,19 +57,30 @@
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
+          runAsUser: 10001
+          runAsNonRoot: true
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
+            cpu: 200m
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
